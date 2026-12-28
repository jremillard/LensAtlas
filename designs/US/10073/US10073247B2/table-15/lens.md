# Wide-angle lens, 5 elements, 2.17 mm, f/2

- lens: US10073247B2/table-15
- source: US10073247B2
- example: Table 15, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.17
- f_number: 2
- half_field_deg: 53
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 4 aspheric surfaces.
The focal length is 2.17 mm at f/2, with a half field of 53 degrees.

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
- Half field: 53.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.723 | 1 | 1.729 / 54.7 | element 1 |
| 2 | 2.318 | 2.643 | air |  |
| 3 | 12.751 | 2.143 | 1.65 / 21.4 | element 2, asphere |
| 4 | 4.411 | 0.05 | air | asphere |
| 5 | 4.712 | 1.661 | 1.583 / 30.2 | element 3, asphere |
| 6 | -2.99 | -0.033 | air | asphere |
| 7 | infinity | 0.133 | air | stop |
| 8 | 3.924 | 1.566 | 1.729 / 54.7 | element 4 |
| 9 | -2.739 | 0.01 | air |  |
| 10 | -2.834 | 0.8 | 1.847 / 23.8 | element 5 |
| 11 | 13.402 | 1.5 | air |  |
| 12 | infinity | 0.4 | 1.517 / 64.2 |  |
| 13 | infinity | 1.122 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -21.881 | -1.3974E-02 | -3.7843E-03 | 7.0819E-04 | -4.1705E-04 | 2.8892E-05 | 2.769E-05 | -1.0114E-05 |
| 4 | 5.6271 | 2.3244E-02 | 4.5052E-04 | -3.682E-03 | -9.8145E-04 | 8.3737E-05 | 6.9501E-05 | -6.7525E-06 |
| 5 | -2.6337 | 5.3677E-02 | 6.1253E-03 | -3.9981E-03 | -1.5533E-03 | 8.9816E-04 | -3.4369E-05 | -1.3133E-05 |
| 6 | -1.2068 | 3.8272E-03 | 1.7377E-03 | 1.4177E-03 | -1.3074E-04 | 4.6725E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.17 | mm | 0.00868 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.85 | mm | 0.0308 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.55 | mm | 0.0924 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.41 | mm | 0.0273 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.46 | mm | 0.0197 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.7 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
