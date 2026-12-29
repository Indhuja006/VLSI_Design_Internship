// Task 02 - Write Verilog
// Combinational digital controller inferred from the supplied practice data.
// Output is 1 only when reset=0, enable=1, input_a=1, and input_b=1.

module digital_controller (
    input  wire reset,
    input  wire enable,
    input  wire input_a,
    input  wire input_b,
    output wire expected_output
);

    assign expected_output = (~reset) & enable & input_a & input_b;

endmodule
