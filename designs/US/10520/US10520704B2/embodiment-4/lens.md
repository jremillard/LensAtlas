# Camera lens, 6 elements, 6.23 mm, f/1.65

- lens: US10520704B2/embodiment-4
- source: US10520704B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.23
- f_number: 1.65
- half_field_deg: 29.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image assembly, image capturing
apparatus and electronic device". It has 6 elements and 8 aspheric surfaces. The focal length is
6.23 mm at f/1.65, with a half field of 29.7 degrees.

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
- Half field: 29.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.634 | 4.333 | 1.804 / 46.5 | element 1 |
| 2 | -14.929 | 0.579 | air |  |
| 3 | -3.844 | 1.2 | 1.639 / 23.5 | element 2, asphere |
| 4 | -7.229 | 0.08 | air | asphere |
| 5 | 37.314 | 2.265 | 1.804 / 46.5 | element 3 |
| 6 | -9.676 | -0.381 | air |  |
| 7 | infinity | 0.461 | air | stop |
| 8 | 4.221 | 1.029 | 1.534 / 55.9 | element 4, asphere |
| 9 | 5.218 | 2.368 | air | asphere |
| 10 | infinity | 1.124 | air |  |
| 11 | 5.903 | 2.651 | 1.534 / 55.9 | element 5, asphere |
| 12 | -5.243 | 0.333 | air | asphere |
| 13 | -2.257 | 0.874 | 1.639 / 23.5 | element 6, asphere |
| 14 | -5.135 | 2 | air | asphere |
| 15 | infinity | 0.55 | 1.517 / 64.2 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.4 | 1.517 / 64.2 |  |
| 18 | infinity | 0.841 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -3.3667 | 2.389E-03 | -5.325E-05 | 0 | 0 |
| 4 | -0.4256 | 5.3873E-03 | -7.1722E-05 | 0 | 0 |
| 8 | -0.63512 | -3.4429E-03 | 6.0452E-05 | 0 | 0 |
| 9 | -1.0094 | -5.5602E-03 | 1.2393E-04 | 0 | 0 |
| 11 | 0.29724 | -1.5767E-03 | -1.0881E-04 | -1.1188E-05 | 1.1338E-06 |
| 12 | -10.384 | -1.1726E-02 | 1.1269E-03 | -2.3371E-05 | -1.7588E-06 |
| 13 | -2.4482 | 6.7368E-03 | -1.0612E-03 | 1.1214E-04 | -6.0532E-06 |
| 14 | -5.8046 | 1.6056E-02 | -1.3994E-03 | 3.8441E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.23 | mm | 0.0249 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -26.42 | mm | 0.211 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.91 | mm | 0.119 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.76 | mm | 0.0781 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 30.44 | mm | 0.244 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.67 | mm | 0.0454 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.15 | mm | 0.0572 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
