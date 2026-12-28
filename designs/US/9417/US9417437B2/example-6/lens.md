# Wide-angle lens, 4 elements, 0.897 mm, f/2.44

- lens: US9417437B2/example-6
- source: US9417437B2
- example: Example 6, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.897
- f_number: 2.44
- half_field_deg: 107.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 4 elements and 6 aspheric surfaces. The focal length is 0.897 mm at f/2.44, with a half field of
107.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 107.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.60416 | 1.12865 | 1.7725 / 49.6 | element 1 |
| 2 | 2.6 | 1.84279 | air |  |
| 3 | -1.24381 | 0.59999 | 1.53391 / 55.89 | element 2, asphere |
| 4 | 1.01729 | 0.15 | air | asphere |
| 5 | 0.7684 | 1.12811 | 1.61399 / 25.53 | element 3, asphere |
| 6 | 9298.17369 | 0.13761 | air | asphere |
| 7 | infinity | 0.22273 | air | stop |
| 8 | -173.69331 | 1.61236 | 1.53391 / 55.89 | element 4, asphere |
| 9 | -0.91526 | 1.3708 | air | asphere |
| 10 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.02525 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 3.4010248E-01 | -1.0306111E-01 | 7.4867139E-03 | -1.3392857E-03 | -2.8864402E-03 | 1.5490655E-03 | 2.5475127E-04 |
| 4 | -1 | 3.5717345E-01 | -7.1248556E-01 | 3.5809611E-01 | 5.9366551E-01 | 9.5266332E-02 | -1.9797731E-01 | -1.371842E-01 |
| 5 | -1 | 1.1942906E-01 | -4.9529291E-01 | 3.9751785E-01 | 2.2522066E-01 | -1.4090959E-01 | 4.6834062E-01 | -1.3491489E-01 |
| 6 | -1 | -1.037667E-01 | 3.5384739E-01 | 5.2921637E-02 | -8.1247249E-02 | 3.4761383E-01 | -6.729699E-01 | -4.020974E-01 |
| 8 | -1 | -4.8089399E-02 | 7.8973458E-01 | -7.7413889E+00 | 2.7622387E+01 | -5.2798777E+01 | 9.5610812E+01 | -3.2772255E+02 |
| 9 | -1 | 1.5377001E-01 | -8.0715651E-01 | 2.4579215E+00 | -3.8436363E+00 | 1.7884375E+00 | 9.7704113E-01 | 1.0893018E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -1.9386788E-05 | -1.2872725E-06 | -1.7902868E-06 | -1.4973753E-06 | -5.3245522E-07 | -5.0870445E-07 | -2.9945676E-07 |
| 4 | 1.5517618E-01 | -8.4128594E-02 | -1.123184E-01 | -8.3661126E-02 | -1.3833416E-01 | -1.0450107E-02 | 5.878936E-02 |
| 5 | -5.7751053E-02 | -1.3463947E-01 | -4.5494233E-02 | -1.8503788E-01 | 3.9359124E-02 | 7.7110283E-02 | 1.2061686E-01 |
| 6 | -8.6537136E-01 | 6.7695118E-01 | 1.1167748E+00 | 7.6702869E-01 | 1.5617873E+00 | 1.9353874E+00 | -3.1679493E+00 |
| 8 | 6.9739811E+02 | 7.2772866E+02 | -6.6929161E+03 | 1.1491679E+04 | -4.5164167E+03 | 4.6941223E+03 | -3.2712017E+04 |
| 9 | -1.5115746E+00 | -4.7075186E+00 | 6.3675607E+00 | -1.5557889E+00 | 5.4721304E-02 | -6.1052912E-01 | 3.2360271E-02 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -1.2526217E-07 | -7.2098014E-08 | -3.9532702E-08 | 5.3885163E-08 |
| 4 | 1.1019828E-01 | 6.1181762E-02 | 5.4388271E-02 | -9.4281034E-02 |
| 5 | 1.2599472E-01 | 6.6458159E-02 | -4.5807396E-02 | -2.0322533E-01 |
| 6 | 2.3902163E+00 | -6.0115454E+00 | -2.7222782E+01 | 2.921042E+01 |
| 8 | 1.8588884E+04 | 7.7905791E+04 | -1.1794492E+05 | 4.8268365E+04 |
| 9 | -3.5849326E-01 | 6.9288132E-01 | -2.3645629E-01 | -4.556756E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.897 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
