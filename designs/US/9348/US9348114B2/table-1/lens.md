# Miniature camera lens, 6 elements, 4.544 mm, f/1.8

- lens: US9348114B2/table-1
- source: US9348114B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.544
- f_number: 1.8
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.544 mm at
f/1.8, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.073622 | air | stop |
| 2 | 5.91674 | 1.007578 | 1.565 / 58 | element 1, asphere |
| 3 | -7.82517 | 0.671487 | air | asphere |
| 4 | -11.5883 | 0.3 | 1.632 / 23.4 | element 2, asphere |
| 5 | 6.82782 | 0.380768 | air | asphere |
| 6 | 7.60422 | 1.085297 | 1.565 / 58 | element 3, asphere |
| 7 | -21.0033 | 0.074713 | air | asphere |
| 8 | -11.0301 | 0.401899 | 1.514 / 56.8 | element 4, asphere |
| 9 | 4.4367 | 0.094268 | air | asphere |
| 10 | 5.22118 | 1.725967 | 1.565 / 58 | element 5, asphere |
| 11 | -1.5565 | 0.05 | air | asphere |
| 12 | 1.85705 | 0.663022 | 1.607 / 26.6 | element 6, asphere |
| 13 | 0.8556 | 1.2 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.383172 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -46.05437 | 1.87828E-02 | -1.61099E-02 | 5.29218E-03 | -1.40097E-03 | 0 | 0 |
| 3 | 15.880578 | -9.06586E-03 | -3.37286E-03 | 3.56959E-04 | -1.78773E-04 | 0 | 0 |
| 4 | 7.334064 | -1.98221E-02 | -2.86871E-04 | -9.74789E-04 | 3.04607E-04 | 0 | 0 |
| 5 | -23.074652 | -5.78739E-03 | -2.43146E-04 | -4.91302E-05 | 2.76644E-05 | 0 | 0 |
| 6 | 0.817823 | -1.17549E-02 | -1.18407E-03 | 1.1426E-04 | -8.13096E-05 | 0 | 0 |
| 7 | 50 | -1.13369E-02 | -1.36233E-03 | -5.0542E-05 | 6.44586E-07 | 0 | 0 |
| 8 | 10.974182 | -9.75661E-03 | 1.0508E-04 | 1.06265E-04 | -2.14377E-06 | 0 | 0 |
| 9 | -33.419352 | -1.07781E-02 | -3.02778E-04 | -1.32779E-04 | 6.20348E-06 | 0 | 0 |
| 10 | -31.200286 | -9.42065E-03 | 3.55678E-04 | -4.76291E-05 | -2.36227E-05 | 5.35181E-06 | -2.51994E-07 |
| 11 | -3.186587 | -1.01283E-02 | 6.6102E-04 | 1.57823E-04 | 6.62146E-06 | -4.33639E-06 | 2.90248E-07 |
| 12 | -7.322823 | -1.40442E-02 | 9.45486E-04 | 2.46147E-05 | -3.1645E-05 | 4.04202E-06 | -1.52938E-07 |
| 13 | -2.908476 | -1.27556E-02 | 1.34209E-03 | -7.79973E-05 | -1.03157E-06 | 2.95485E-07 | -9.64765E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5442 | mm | 0.0182 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.157 | mm | 0.0493 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.84 | mm | 0.0547 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.071 | mm | 0.0806 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.135 | mm | 0.0491 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.349 | mm | 0.0188 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.516 | mm | 0.0281 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 40 deg | 3.813 | mm | 0.0763 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
- **Doubtful value** `f_element2` (calculated -6.75547): printed -6.84, table gives -6.756.
- **Doubtful value** `f_element6` (calculated -3.48545): printed -3.516, table gives -3.485.
- **Doubtful value** `ih` (calculated 3.90742): the printed height is that without distortion.
