# Camera lens, 6 elements, 10.29 mm, f/2.65

- lens: US9709776B2/embodiment-6
- source: US9709776B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.29
- f_number: 2.65
- half_field_deg: 16.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 10.29 mm at f/2.65, with a half field of 16.6 degrees.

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
- Half field: 16.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7 | air | stop |
| 2 | 2.969 | 1.573 | 1.535 / 55.8 | element 1, asphere |
| 3 | 36.121 | 0.262 | air | asphere |
| 4 | 17.158 | 0.27 | 1.639 / 23.3 | element 2, asphere |
| 5 | 4.349 | 0.715 | air | asphere |
| 6 | 84.911 | 0.633 | 1.53 / 55.8 | element 3, asphere |
| 7 | 30.928 | 0.854 | air | asphere |
| 8 | 21.778 | 0.958 | 1.53 / 55.8 | element 4, asphere |
| 9 | -14.185 | 2.428 | air | asphere |
| 10 | 43.652 | 0.894 | 1.53 / 55.8 | element 5, asphere |
| 11 | 3.358 | 0.218 | air | asphere |
| 12 | 33.517 | 1.189 | 1.639 / 23.3 | element 6, asphere |
| 13 | -16.204 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.281 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.074986 | 1.1651E-03 | -1.8684E-04 | 4.382E-04 | -1.1942E-04 | 1.8372E-05 | 0 | 0 |
| 3 | 90 | -2.3906E-03 | 9.571E-05 | 6.2465E-03 | -3.8193E-03 | 1.0129E-03 | -1.0708E-04 | 0 |
| 4 | 83.391 | -2.2896E-02 | 1.6533E-02 | 3.772E-03 | -6.3869E-03 | 2.026E-03 | -2.4115E-04 | 0 |
| 5 | -2.9661 | -1.1158E-02 | 2.1756E-02 | -2.3316E-03 | -1.5179E-03 | 2.3921E-04 | 0 | 0 |
| 6 | -90 | -4.9618E-03 | 5.7146E-03 | 4.0341E-03 | -2.6169E-03 | 6.3931E-04 | -6.523E-05 | 0 |
| 7 | 85.447 | 3.5629E-04 | 4.2327E-03 | 2.1346E-03 | -1.4028E-03 | 3.5252E-04 | -3.3367E-05 | 0 |
| 8 | -28.282 | 3.9064E-04 | 1.1892E-03 | -6.9347E-05 | 1.2647E-06 | 0 | 0 | 0 |
| 9 | 30.78 | -1.8265E-03 | 2.8991E-04 | 5.112E-05 | -2.1167E-07 | 0 | 0 | 0 |
| 10 | -80.856 | -3.0613E-02 | -3.3756E-03 | 2.3475E-03 | -3.9401E-04 | 1.6791E-05 | 2.8211E-06 | -2.7409E-07 |
| 11 | -0.09033 | -4.2786E-02 | 3.1872E-03 | 9.7461E-04 | -3.1169E-04 | 3.7566E-05 | -2.141E-06 | 4.697E-08 |
| 12 | -55.11 | -1.0456E-02 | 7.0995E-03 | -1.4845E-03 | 1.6146E-04 | -9.8693E-06 | 3.4418E-07 | -6.6109E-09 |
| 13 | 6.2595 | -1.3095E-03 | 4.3723E-03 | -9.4105E-04 | 9.3942E-05 | -4.9655E-06 | 1.4599E-07 | -2.8962E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.29 | mm | 0.0412 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.95 | mm | 0.0476 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.2 | mm | 0.0736 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -92.17 | mm | 0.737 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 16.36 | mm | 0.131 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.92 | mm | 0.0554 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 17.26 | mm | 0.138 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
