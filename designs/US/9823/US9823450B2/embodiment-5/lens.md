# Wide-angle lens, 5 elements, 3.32 mm, f/3

- lens: US9823450B2/embodiment-5
- source: US9823450B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.32
- f_number: 3
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 8 aspheric surfaces. The focal length is 3.32 mm at f/3,
with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.9982 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 201.3888963 | 0.948 | 1.668 / 56.44 | element 1 |
| 2 | 4.60712987 | 11.819 | air |  |
| 3 | 3.333268522 | 1.557 | 1.516 / 56.86 | element 2, asphere |
| 4 | -12.97874943 | 0 | air | asphere |
| 5 | infinity | 2.463 | air | stop |
| 6 | -2.328799963 | 0.327 | 1.647 / 21.54 | element 3, asphere |
| 7 | 19.01199045 | 0.143 | air | asphere |
| 8 | 9.455432179 | 2.238 | 1.541 / 57.47 | element 4, asphere |
| 9 | -3.044998784 | 1.08 | air | asphere |
| 10 | 7.376771778 | 1.225 | 1.565 / 58 | element 5, asphere |
| 11 | 9.905486953 | 0.8 | air | asphere |
| 12 | infinity | 0.7 | 1.517 / 64.13 |  |
| 13 | infinity | 1.933 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.4060131 | 9.955483E-04 | -9.485329E-05 | 3.996271E-05 | -2.18953E-05 |
| 4 | -29.64654 | -6.713839E-04 | 7.478044E-05 | -1.764698E-04 | 1.477251E-05 |
| 6 | -0.1120562 | -6.539781E-03 | -3.334534E-03 | 6.727982E-04 | -3.714864E-05 |
| 7 | 28.36832 | 1.214086E-03 | -3.172889E-03 | 7.024884E-04 | -5.181799E-05 |
| 8 | 1.769433 | 1.356116E-03 | -1.342179E-03 | 2.161258E-04 | -1.332486E-05 |
| 9 | -0.7118802 | -1.964251E-04 | 2.867643E-05 | 6.295893E-05 | -5.098695E-06 |
| 10 | 0.5107316 | 3.268539E-04 | -3.891963E-05 | 6.692745E-06 | -3.912496E-07 |
| 11 | -2.221575 | 1.126932E-04 | -1.922253E-04 | 2.029815E-05 | -9.102845E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.32 | mm | 0.0133 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.045 | mm | 0.0564 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.291 | mm | 0.0423 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.162 | mm | 0.0253 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.526 | mm | 0.0362 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 43.381 | mm | 0.347 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated -3.18742): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
