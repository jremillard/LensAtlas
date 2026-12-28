# Wide-angle lens, 6 elements, 1.56 mm, f/2.44

- lens: US11822058B2/example-2
- source: US11822058B2
- example: Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.56
- f_number: 2.44
- half_field_deg: 74.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 1.56 mm at f/2.44, with a half field of 74.9
degrees.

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
- Half field: 74.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2827 | 1.544 / 55.93 | element 1, asphere |
| 2 | 0.8571 | 0.4966 | air | asphere |
| 3 | 26.5181 | 0.23 | 1.671 / 19.24 | element 2, asphere |
| 4 | -9.412 | 0.0254 | air | asphere |
| 5 | -36.5464 | 0.3657 | 1.535 / 55.69 | element 3, asphere |
| 6 | -1.1886 | -0.0893 | air | asphere |
| 7 | infinity | 0.1093 | air | stop |
| 8 | 1.6726 | 0.5149 | 1.544 / 55.93 | element 4, asphere |
| 9 | -1.7248 | 0.1312 | air | asphere |
| 10 | -1.6775 | 0.254 | 1.661 / 20.37 | element 5, asphere |
| 11 | 9.262 | 0.3515 | air | asphere |
| 12 | 1.8169 | 0.5994 | 1.535 / 55.69 | element 6, asphere |
| 13 | 1.8742 | 0.2 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.6112 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.392219E-02 | -4.430133E-03 | 4.844066E-03 | -1.563823E-03 | -4.211635E-03 | 3.536781E-03 | -6.913156E-04 |
| 2 | 0 | 1.036358E-01 | 8.785458E-01 | -2.484113E+00 | 2.651993E+00 | 1.951556E+01 | -3.956064E+01 | -1.770514E+01 |
| 3 | 0 | -8.532409E-01 | -2.199725E+00 | 7.175694E+00 | -1.25571E+01 | -2.046596E+01 | 1.071776E+02 | -2.731939E+00 |
| 4 | 0 | -4.660641E-01 | -5.402284E-01 | -1.790582E-01 | 2.160778E+01 | -6.356835E+01 | -2.485835E+01 | 2.807331E+02 |
| 5 | 0 | 4.617597E-01 | 3.591807E-01 | -1.340957E+00 | -1.767355E+00 | 6.41188E+00 | -6.857459E+00 | 7.080177E+00 |
| 6 | 0 | 9.119539E-02 | -8.614276E-02 | 1.360568E+00 | -4.040194E+00 | -1.117594E+00 | -4.908893E-01 | 1.605611E+01 |
| 8 | 0 | -4.430769E-02 | 8.80029E-02 | -6.29943E-01 | 8.302111E-01 | -4.055238E-01 | 2.336965E-01 | -2.722468E+00 |
| 9 | 0 | -2.027804E-01 | 2.13544E-01 | 3.012335E-01 | -3.408574E-01 | 2.602568E-01 | 1.002598E-01 | -9.60467E-01 |
| 10 | 0 | -1.147122E-01 | 6.556013E-02 | -3.292123E-01 | 1.169337E+00 | -7.4896E-01 | -6.070228E-01 | 1.158893E+00 |
| 11 | 0 | 1.652743E-01 | 1.288818E-01 | -1.335148E-01 | -9.452518E-02 | -3.138005E-02 | 1.71643E-01 | 1.306156E-02 |
| 12 | 0 | -3.173237E-01 | 1.984801E-01 | -1.030667E-01 | 6.104696E-02 | -3.850738E-02 | 3.421267E-03 | 3.191152E-03 |
| 13 | 0 | -2.557944E-01 | 9.387192E-02 | -3.001033E-02 | 6.034214E-03 | -1.893832E-03 | 3.579695E-05 | 4.920929E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.56 | mm | 0.00624 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 74.9 deg | 1.81 | mm | 0.0362 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
