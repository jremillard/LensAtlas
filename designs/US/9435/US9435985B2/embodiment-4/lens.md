# Wide-angle lens, 5 elements, 2.61 mm, f/2.8

- lens: US9435985B2/embodiment-4
- source: US9435985B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.61
- f_number: 2.8
- half_field_deg: 49.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 2.61 mm at f/2.8, with a half field of 49.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.301 | 0.3 | 1.544 / 55.9 | element 1, asphere |
| 2 | 3.434 | 0.708 | air | asphere |
| 3 | infinity | 0.036 | air | stop |
| 4 | 4.251 | 0.552 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.058 | 0.39 | air | asphere |
| 6 | -1.442 | 0.25 | 1.639 / 23.5 | element 3, asphere |
| 7 | -11.298 | 0.046 | air | asphere |
| 8 | -6.543 | 1.114 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.742 | 0.035 | air | asphere |
| 10 | 1.925 | 0.555 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.637 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.459 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.9085 | 7.5263E-02 | -3.3172E-02 | -2.006E-02 | 5.3138E-02 | -4.6705E-02 | 1.1954E-02 | 0 |
| 2 | -84.208 | 3.1033E-01 | -5.7483E-01 | 8.3829E-01 | -8.0969E-01 | 3.8528E-01 | -6.9581E-02 | 0 |
| 4 | -90 | -2.3441E-02 | -3.3015E-01 | -1.068E+00 | 2.4525E+00 | -7.1247E+00 | 0 | 0 |
| 5 | 2.8391 | -2.8323E-01 | 1.6384E-01 | -1.9718E+00 | 4.3545E+00 | -4.8141E+00 | 0 | 0 |
| 6 | -2.4884 | -6.4052E-01 | 2.1203E-01 | 4.0849E-02 | 2.0864E-01 | -2.352E-02 | 0 | 0 |
| 7 | -68.86 | -2.6123E-01 | 3.768E-02 | 3.2942E-01 | -3.2749E-01 | 9.2836E-02 | 0 | 0 |
| 8 | 23.235 | 8.3204E-02 | -4.582E-01 | 9.2314E-01 | -1.0429E+00 | 7.2681E-01 | -2.9618E-01 | 5.4493E-02 |
| 9 | -2.1563 | -9.3375E-02 | 5.0599E-02 | -3.2595E-02 | 3.6349E-03 | 1.7583E-02 | -5.6433E-03 | 0 |
| 10 | -33.966 | -7.4122E-03 | -4.973E-02 | 3.6601E-02 | -1.2392E-02 | 2.3143E-03 | -2.3055E-04 | 9.5769E-06 |
| 11 | -4.2058 | -5.9667E-02 | 2.1085E-02 | -6.0918E-03 | 1.1382E-03 | -1.2791E-04 | 7.7661E-06 | -2.0584E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.61 | mm | 0.0104 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 87.24 | mm | 0.698 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.61 | mm | 0.0209 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.44 | mm | 0.0115 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.06 | mm | 0.0165 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
