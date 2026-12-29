`timescale 1ns/1ps

module digital_controller_tb;

    reg reset, enable, input_a, input_b;
    wire expected_output;
    reg [4:0] failures;
    integer i;

    reg [3:0] test_vectors [0:15];
    reg expected [0:15];

    digital_controller dut (
        .reset(reset),
        .enable(enable),
        .input_a(input_a),
        .input_b(input_b),
        .expected_output(expected_output)
    );

    initial begin
        failures = 0;

        // Supplied practice-data.csv, rows T01 through T16.
        test_vectors[0]  = 4'b0000; expected[0]  = 0;
        test_vectors[1]  = 4'b0001; expected[1]  = 0;
        test_vectors[2]  = 4'b0010; expected[2]  = 0;
        test_vectors[3]  = 4'b0011; expected[3]  = 0;
        test_vectors[4]  = 4'b0100; expected[4]  = 0;
        test_vectors[5]  = 4'b0101; expected[5]  = 0;
        test_vectors[6]  = 4'b0110; expected[6]  = 0;
        test_vectors[7]  = 4'b0111; expected[7]  = 1;
        test_vectors[8]  = 4'b1000; expected[8]  = 0;
        test_vectors[9]  = 4'b1001; expected[9]  = 0;
        test_vectors[10] = 4'b1010; expected[10] = 0;
        test_vectors[11] = 4'b1011; expected[11] = 0;
        test_vectors[12] = 4'b1100; expected[12] = 0;
        test_vectors[13] = 4'b1101; expected[13] = 0;
        test_vectors[14] = 4'b1110; expected[14] = 0;
        test_vectors[15] = 4'b1111; expected[15] = 0;

        $display("CASE, RESET ENABLE A B, EXPECTED, OBSERVED, RESULT");
        for (i = 0; i < 16; i = i + 1) begin
            {reset, enable, input_a, input_b} = test_vectors[i];
            #5;
            if (expected_output !== expected[i]) begin
                $display("T%02d, %b%b%b%b, %b, %b, FAIL",
                         i+1, reset, enable, input_a, input_b,
                         expected[i], expected_output);
                failures = failures + 1;
            end else begin
                $display("T%02d, %b%b%b%b, %b, %b, PASS",
                         i+1, reset, enable, input_a, input_b,
                         expected[i], expected_output);
            end
        end

        // Simulation-only unknown-value checks. These are not physical input values.
        reset = 0; enable = 1; input_a = 1'bx; input_b = 1;
        #5;
        $display("EXTRA missing/unknown input_a: observed=%b (expected X in 4-state simulation)",
                 expected_output);

        reset = 1'bx; enable = 1; input_a = 1; input_b = 1;
        #5;
        $display("EXTRA unknown reset: observed=%b (expected X in 4-state simulation)",
                 expected_output);

        if (failures == 0)
            $display("SUMMARY: All 16 supplied data cases passed.");
        else
            $display("SUMMARY: %0d supplied data case(s) failed.", failures);

        $finish;
    end

endmodule
