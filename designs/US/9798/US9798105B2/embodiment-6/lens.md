# Wide-angle lens, 4 elements, 1.05 mm, f/2.75

- lens: US9798105B2/embodiment-6
- source: US9798105B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.05
- f_number: 2.75
- half_field_deg: 57.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 4 elements and 6 aspheric surfaces. The focal length
is 1.05 mm at f/2.75, with a half field of 57.5 degrees.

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
- Half field: 57.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.217 | 2.071 | 1.544 / 55.9 | element 1, asphere |
| 2 | 0.642 | 0.5 | air | asphere |
| 3 | 2.974 | 0.905 | 1.645 / 22.5 | element 2, conic |
| 4 | 2.56 | 0.05 | air | conic |
| 5 | infinity | -0.011 | air | stop |
| 6 | 1.003 | 0.951 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.652 | 0.07 | air | asphere |
| 8 | 2.347 | 0.311 | 1.632 / 23.4 | element 4, asphere |
| 9 | 0.969 | 0.2 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.05 | air |  |
| 12 | infinity | 0.4 | 1.517 / 64.2 |  |
| 13 | infinity | 0.563 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | -2.7258E-03 | 1.4644E-04 | 0 | 0 |
| 2 | -1.0442 | -4.7566E-03 | 2.4162E-02 | 1.0853E-01 | 0 |
| 3 | -55.266 | 0 | 0 | 0 | 0 |
| 4 | 34.353 | 0 | 0 | 0 | 0 |
| 6 | -9.8792 | 8.9356E-01 | -2.677E+00 | 7.2119E+00 | -7.0487E+00 |
| 7 | -0.55052 | -5.2808E-01 | 3.1453E+00 | -8.6639E+00 | 1.0678E+01 |
| 8 | -1 | -1.8879E+00 | 3.0078E+00 | -5.5274E+00 | -1.8428E+00 |
| 9 | -1 | -1.4565E+00 | 2.1929E+00 | -2.6938E+00 | 1.4169E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.05 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.42 | mm | 0.0114 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -202.59 | mm | 1.62 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.91 | mm | 0.00728 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.86 | mm | 0.0229 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -199.55): nearly zero-power meniscus; table gives
  -199.55, printed -202.59, within radius rounding.
