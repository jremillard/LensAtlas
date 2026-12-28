# Camera lens, 8 elements, 3.67 mm, f/1.8

- lens: US10007086B2/embodiment-1
- source: US10007086B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 1.8
- half_field_deg: 42.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens assembly,
image capturing device and electronic device". It has 8 elements and 4 aspheric surfaces. The focal
length is 3.67 mm at f/1.8, with a half field of 42.4 degrees.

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
- Half field: 42.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.669 | 0.8 | 1.729 / 54.7 | element 1 |
| 2 | 2.413 | 1.602 | air |  |
| 3 | -65.926 | 0.6 | 1.603 / 38 | element 2 |
| 4 | 7.278 | 0.1 | air |  |
| 5 | 10.091 | 2.793 | 2.144 / 17.8 | element 3, asphere |
| 6 | 30.373 | 0.1 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 6.68 | 2.795 | 1.786 / 44.2 | element 4 |
| 9 | -3.92 | 0.103 | air |  |
| 10 | -8.765 | 0.6 | 1.844 / 24.8 | element 5, asphere |
| 11 | 5.247 | 0.162 | air | asphere |
| 12 | 7.165 | 2.941 | 1.729 / 54.7 | element 6 |
| 13 | -8.809 | 0.1 | air |  |
| 14 | 7.308 | 1.273 | 1.729 / 54.7 | element 7 |
| 15 | 11.029 | 0.1 | air |  |
| 16 | 5.445 | 0.8 | 1.729 / 54.7 | element 8 |
| 17 | 5.39 | 1.5 | air |  |
| 18 | infinity | 0.4 | 1.517 / 64.2 |  |
| 19 | infinity | 2.034 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0.81166 | 1.5899E-04 | -6.9243E-05 | 3.4945E-05 | -5.2221E-06 | 0 |
| 6 | 55.467 | 1.0212E-03 | 5.3267E-04 | -1.4216E-04 | 2.2537E-05 | 3.2813E-06 |
| 10 | 1.4925 | -1.1629E-03 | -2.8426E-04 | -1.133E-05 | 5.5461E-06 | -1.2435E-06 |
| 11 | 0.84227 | -3.5904E-04 | -2.1883E-04 | -3.2271E-07 | 1.4112E-06 | -1.5844E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.16 | mm | 0.0413 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.83 | mm | 0.0866 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.31 | mm | 0.0985 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.56 | mm | 0.0285 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.81 | mm | 0.0305 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.87 | mm | 0.047 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 25.96 | mm | 0.208 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 142.45 | mm | 1.14 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
