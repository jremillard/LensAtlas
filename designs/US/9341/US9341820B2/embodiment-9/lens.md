# Miniature camera lens, 5 elements, 7.81 mm, f/1.83

- lens: US9341820B2/embodiment-9
- source: US9341820B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.81
- f_number: 1.83
- half_field_deg: 19.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 7.81 mm at f/1.83, with a half field of 19.7 degrees.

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
- Half field: 19.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.369 | air | stop |
| 2 | 4.256 | 0.98 | 1.544 / 55.9 | element 1, asphere |
| 3 | 10.566 | 1.015 | air | asphere |
| 4 | -27.721 | 0.5 | 1.633 / 23.4 | element 2, asphere |
| 5 | 6.825 | 0.386 | air | asphere |
| 6 | 2.59 | 1.123 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.787 | 0.482 | air | asphere |
| 8 | 2.664 | 1.68 | 1.544 / 55.9 | element 4, asphere |
| 9 | 4.971 | 0.485 | air | asphere |
| 10 | 2.184 | 0.909 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.957 | 1.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.958 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.7257 | -9.0723E-04 | -7.1174E-04 | 5.7658E-05 | -4.653E-05 | 7.5583E-06 | -9.0739E-07 | 0 |
| 3 | -14.703 | -8.7041E-03 | -1.705E-03 | 3.6757E-04 | -8.4903E-05 | 1.186E-05 | -8.5881E-07 | 0 |
| 4 | -50 | -1.7874E-02 | -2.5207E-03 | 1.6376E-03 | -3.6875E-04 | 6.956E-05 | -8.0356E-06 | 3.6294E-07 |
| 5 | 2.9909 | -2.5164E-02 | 1.9995E-03 | -4.5654E-05 | 1.0978E-05 | 5.1926E-06 | -9.3665E-07 | 7.3674E-09 |
| 6 | -0.2779 | -2.377E-02 | 3.9031E-03 | -1.2303E-03 | 1.5859E-04 | -1.7682E-06 | -7.4364E-07 | 1.2945E-08 |
| 7 | 0 | -3.2411E-02 | 5.0197E-03 | -2.6624E-03 | 6.6021E-04 | -9.4952E-05 | 8.9509E-06 | -4.4528E-07 |
| 8 | -1.898 | -1.9548E-03 | 4.0671E-03 | -2.4874E-03 | 7.9789E-04 | -1.824E-04 | 2.4274E-05 | -1.372E-06 |
| 9 | -20 | -1.4866E-02 | 2.1752E-02 | -7.7154E-03 | 1.6639E-03 | -2.0773E-04 | 9.5262E-06 | 8.4835E-08 |
| 10 | -6.7345 | -2.1419E-02 | -1.4158E-02 | 1.2313E-02 | -4.9403E-03 | 1.1618E-03 | -1.4813E-04 | 7.7003E-06 |
| 11 | -3.555 | -2.578E-02 | -1.4664E-03 | 3.5233E-03 | -1.3981E-03 | 2.8974E-04 | -3.1958E-05 | 1.4702E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.81 | mm | 0.0312 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.42 | mm | 0.0994 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.61 | mm | 0.0689 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 22.39 | mm | 0.179 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.39 | mm | 0.0671 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 92.26 | mm | 0.738 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
