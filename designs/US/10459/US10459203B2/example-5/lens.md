# Miniature camera lens, 7 elements, 4.082 mm, f/1.783

- lens: US10459203B2/example-5
- source: US10459203B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.082
- f_number: 1.783
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.082 mm at f/1.783, with a
half field of 40.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- F-number 1.783 (focal length divided by entrance pupil diameter).
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6328 | 0.5929 | 1.544 / 56.11 | element 1, asphere |
| 2 | 6.1955 | 0.02 | air | asphere |
| 3 | 2.7914 | 0.1662 | 1.661 / 20.35 | element 2, asphere |
| 4 | 2.0053 | 0.2253 | air | asphere |
| 5 | 3.8029 | 0.2659 | 1.544 / 56.11 | element 3, asphere |
| 6 | 7.4260 | 0.2888 | air | asphere |
| 7 | -10.6351 | 0.3235 | 1.544 / 56.11 | element 4, asphere |
| 8 | -5.5393 | 0.2158 | air | asphere |
| 9 | -3.1872 | 0.23 | 1.650 / 21.52 | element 5, asphere |
| 10 | -8.3961 | 0.1676 | air | asphere |
| 11 | 3.6940 | 0.7181 | 1.650 / 21.52 | element 6, asphere |
| 12 | 3.3058 | 0.1 | air | asphere |
| 13 | 1.8894 | 0.6334 | 1.534 / 55.66 | element 7, asphere |
| 14 | 1.5902 | 0.1712 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 16 | infinity | 0.5517 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.02608948 | -1.180297E-02 | 5.912673E-02 | -2.071003E-01 | 3.636707E-01 | -3.777332E-01 | 2.151853E-01 | -6.296787E-02 | 6.237525E-03 |
| 2 | -13.75731 | -9.343538E-02 | 2.260252E-01 | -4.775557E-01 | 6.909691E-01 | -6.905273E-01 | 4.477653E-01 | -1.716854E-01 | 2.9121342E-02 |
| 3 | -9.000159 | -9.888735E-02 | 1.74393E-01 | -1.996546E-01 | 1.708685E-02 | 4.211534E-01 | -6.028402E-01 | 3.493936E-01 | -7.5071581E-02 |
| 4 | -2.00001 | -5.70076E-02 | 1.237706E-01 | -6.757765E-01 | 2.675257E+00 | -5.848008E+00 | 7.36161E+00 | -4.903291E+00 | 1.340907716E+00 |
| 5 | 5.396759 | -3.703712E-02 | -1.095054E-01 | 7.407411E-01 | -3.028763E+00 | 6.925041E+00 | -8.596335E+00 | 5.589189E+00 | -1.486573473E+00 |
| 6 | -3.142758 | -1.300489E-02 | -1.740201E-01 | 8.812542E-01 | -2.662834E+00 | 4.85562E+00 | -4.905205E+00 | 2.619759E+00 | -5.73681312E-01 |
| 7 | -53.4496 | -7.90102E-02 | -1.377806E-02 | -1.353535E-01 | 2.618856E-01 | 3.247314E-02 | -4.629144E-01 | 5.187094E-01 | -1.98234726E-01 |
| 8 | 16.47567 | -3.718506E-02 | 8.145438E-02 | -5.832553E-01 | 1.339305E+00 | -1.71349E+00 | 1.31573E+00 | -5.547641E-01 | 9.784194E-02 |
| 9 | -1.886335 | -2.388695E-02 | 1.411841E-01 | -6.424439E-01 | 1.297897E+00 | -1.591851E+00 | 1.155108E+00 | -4.590689E-01 | 7.6726075E-02 |
| 10 | 29.13499 | -1.23259E-01 | 5.420246E-02 | -1.999485E-02 | 9.631672E-02 | -1.771018E-01 | 1.350382E-01 | -4.638649E-02 | 5.981131E-03 |
| 11 | -49.99995 | 1.354135E-02 | -2.672998E-01 | 3.866085E-01 | -3.512278E-01 | 2.004651E-01 | -7.280221E-02 | 1.569418E-02 | -1.49903E-03 |
| 12 | -34.58415 | -4.778113E-02 | -1.890693E-02 | 3.147563E-02 | -1.950289E-02 | 6.210579E-03 | -1.066927E-03 | 9.178985E-05 | -2.891E-06 |
| 13 | -0.9218118 | -4.237182E-01 | 2.552317E-01 | -9.521465E-02 | 2.287394E-02 | -3.474639E-03 | 3.198017E-04 | -1.6209E-05 | 3.47E-07 |
| 14 | -0.9276724 | -2.710924E-01 | 1.458954E-01 | -5.822372E-02 | 1.574548E-02 | -2.75163E-03 | 2.944932E-04 | -1.744426E-05 | 4.36E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.082 | mm | 0.0163 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The text puts the stop between the second and the third lens without its distance. Surface 5, the
  smallest printed effective radius (0.935 mm), is used for it.
