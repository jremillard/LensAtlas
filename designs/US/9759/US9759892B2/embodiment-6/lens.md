# Wide-angle lens, 5 elements, 2.98 mm, f/2.15

- lens: US9759892B2/embodiment-6
- source: US9759892B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.98
- f_number: 2.15
- half_field_deg: 70.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly,
image capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 2.98 mm at f/2.15, with a half field of 70.5 degrees.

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
- Half field: 70.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 265.513 | 0.892 | 1.544 / 56 | element 1, asphere |
| 2 | 2.41 | 2.043 | air | asphere |
| 3 | -26.246 | 3.2 | 1.639 / 23.5 | element 2, asphere |
| 4 | -31.894 | 0.47 | air | asphere |
| 5 | -60.848 | 1.018 | 1.544 / 56 | element 3, asphere |
| 6 | -3.822 | -0.297 | air | asphere |
| 7 | infinity | 2.118 | air | stop |
| 8 | 4.228 | 3.315 | 1.544 / 56 | element 4, asphere |
| 9 | -2.25 | 0.121 | air | asphere |
| 10 | -1.636 | 0.547 | 1.639 / 23.5 | element 5, asphere |
| 11 | -4.864 | 1 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 1 | air |  |
| 14 | infinity | 0.5 | 1.517 / 64.2 |  |
| 15 | infinity | 1.039 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | 2.2088E-03 | -1.6889E-04 | 5.8802E-06 | -6.8E-08 | -1.8707E-11 |
| 2 | -0.91836 | 1.2597E-02 | -3.5259E-04 | 5.5656E-04 | -5.6132E-05 | 4.3259E-18 |
| 3 | 38.347 | -5.6443E-04 | 3.6732E-04 | -2.8821E-04 | 4.1424E-06 | 0 |
| 4 | -79.269 | 2.2529E-02 | -9.0532E-04 | -5.7969E-04 | 1.3589E-04 | 0 |
| 5 | 99 | 2.4837E-02 | -3.0108E-03 | -2.7971E-04 | 1.1093E-04 | 0 |
| 6 | 0.41736 | 1.1782E-03 | -1.6949E-04 | -1.9268E-04 | 5.0712E-05 | 0 |
| 8 | 1.4622 | -6.1491E-03 | -5.5244E-04 | 3.6965E-06 | -2.1554E-05 | 0 |
| 9 | -0.54658 | 1.0499E-04 | 3.667E-03 | -5.2793E-04 | 3.2697E-05 | 0 |
| 10 | -0.72154 | 3.9123E-02 | -4.0368E-03 | 4.7049E-04 | -6.0446E-06 | 0 |
| 11 | -1 | 3.0532E-02 | -5.0863E-03 | 5.1338E-04 | -2.1734E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.98 | mm | 0.0119 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.48 | mm | 0.0358 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -297.84 | mm | 2.38 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.45 | mm | 0.0596 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.29 | mm | 0.0263 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.14 | mm | 0.0331 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- The blank cells of the A12 row are lost; −1.8707E−11 is read as surface 1 as in embodiments 1 and
  2. The column of the second value is uncertain (taken as surface 2); its effect is negligible on
  any surface.
