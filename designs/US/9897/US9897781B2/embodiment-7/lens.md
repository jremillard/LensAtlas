# Wide-angle lens, 7 elements, 2.624 mm, f/2

- lens: US9897781B2/embodiment-7
- source: US9897781B2
- example: Embodiment 7, TABLE-US-00023 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.624
- f_number: 2
- half_field_deg: 89.95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 12 aspheric surfaces. The focal length is 2.624 mm at f/2,
with a half field of 89.95 degrees.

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
- Half field: 89.9493 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.68225754 | 1.452 | 1.517 / 64.2 | element 1 |
| 2 | 7.298337231 | 2.569 | air |  |
| 3 | 12.45650401 | 0.801 | 1.565 / 58 | element 2, asphere |
| 4 | 3.703993783 | 3.249 | air | asphere |
| 5 | 26.31626205 | 11.783 | 1.565 / 54.5 | element 3, asphere |
| 6 | -8.639493018 | 0.288 | air | asphere |
| 7 | infinity | -0.238 | air | stop |
| 8 | 4.064827254 | 3.088 | 1.565 / 54.5 | element 4, asphere |
| 9 | -6.157385138 | 0.381 | air | asphere |
| 10 | -5.983904009 | 0.539 | 1.65 / 21.4 | element 5, asphere |
| 11 | 4.033827477 | 0.304 | air | asphere |
| 12 | 7.747863642 | 1.401 | 1.565 / 58 | element 6, asphere |
| 13 | -28.036996 | 1.355 | air | asphere |
| 14 | 5.390659247 | 1.506 | 1.565 / 58 | element 7, asphere |
| 15 | 11.86441879 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.9030763 | 5.880567E-06 | -9.730617E-07 | -2.310852E-08 | -4.725049E-11 | 5.367362E-12 | 1.227442E-13 |
| 4 | -0.4595732 | -9.443819E-04 | -1.635615E-05 | -1.587081E-07 | -2.652918E-08 | -4.457863E-10 | 2.169467E-13 |
| 5 | -50 | -4.563615E-04 | 1.59796E-06 | -7.908511E-08 | -1.561461E-09 | 2.620859E-10 | -1.551709E-13 |
| 6 | -10.46589 | -1.581222E-03 | 2.714524E-04 | -3.412224E-05 | 2.622719E-06 | 2.005928E-17 | 1.324728E-19 |
| 8 | -0.605769 | 1.437279E-03 | 2.842665E-04 | -3.017984E-05 | 3.098673E-06 | 8.366494E-17 | -2.78123E-19 |
| 9 | -13.11842 | -1.417862E-03 | -3.717249E-04 | 8.915012E-05 | -1.558203E-05 | 6.809498E-17 | 2.399736E-18 |
| 10 | 3.174776 | -1.714679E-03 | -4.645822E-04 | 1.085692E-04 | -2.195867E-05 | 1.330467E-16 | 4.337817E-18 |
| 11 | -2.282722 | -3.659798E-03 | 9.887462E-04 | -1.137058E-04 | 8.812954E-06 | 6.016375E-17 | -1.279233E-19 |
| 12 | -18.12252 | 5.412554E-03 | -1.604392E-04 | 7.668277E-06 | -1.390266E-06 | 8.098117E-17 | -3.251733E-20 |
| 13 | 29.78964 | -4.300685E-05 | 7.089932E-04 | 1.354278E-05 | -4.248948E-06 | -4.650184E-17 | 2.923311E-18 |
| 14 | -6.908811 | -1.416516E-03 | 6.629764E-06 | 3.272746E-06 | -7.201025E-08 | -5.103509E-11 | 1.776374E-19 |
| 15 | -1.384227 | -2.848358E-03 | -8.033915E-06 | 4.388326E-06 | -1.192304E-07 | 7.933572E-10 | 6.543896E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.624 | mm | 0.0105 | printed | TABLE-US-00023 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.082 | mm | 0.129 | printed | TABLE-US-00023 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.619 | mm | 0.077 | printed | TABLE-US-00023 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.067 | mm | 0.105 | printed | TABLE-US-00023 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.849 | mm | 0.0388 | printed | TABLE-US-00023 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.6 | mm | 0.051 | printed | TABLE-US-00023 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.864 | mm | 0.0869 | printed | TABLE-US-00023 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 16.078 | mm | 0.129 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
