# Camera lens, 6 elements, 11.18 mm, f/2.91

- lens: US9709776B2/embodiment-2
- source: US9709776B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.18
- f_number: 2.91
- half_field_deg: 18.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 11.18 mm at f/2.91, with a half field of 18.9 degrees.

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
- Half field: 18.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7 | air | stop |
| 2 | 2.772 | 1.657 | 1.544 / 55.9 | element 1, asphere |
| 3 | -23.142 | 0.33 | air | asphere |
| 4 | -19.621 | 0.411 | 1.639 / 23.5 | element 2, asphere |
| 5 | 4.989 | 0.846 | air | asphere |
| 6 | 13.439 | 0.571 | 1.639 / 23.5 | element 3, asphere |
| 7 | 16.143 | 0.581 | air | asphere |
| 8 | 12.429 | 0.796 | 1.544 / 55.9 | element 4, asphere |
| 9 | 8.459 | 1.133 | air | asphere |
| 10 | -34.265 | 0.847 | 1.544 / 55.9 | element 5, asphere |
| 11 | 5.627 | 0.252 | air | asphere |
| 12 | 16.343 | 1.806 | 1.639 / 23.5 | element 6, asphere |
| 13 | -86.775 | 0.493 | air | asphere |
| 14 | infinity | 0.345 | 1.517 / 64.2 |  |
| 15 | infinity | 0.502 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.11097 | 4.3036E-04 | -2.5886E-04 | 4.3189E-04 | -1.3036E-04 | 1.9938E-05 | 0 | 0 |
| 3 | -90 | -5.9464E-03 | -7.4234E-04 | 6.3862E-03 | -3.7798E-03 | 9.9761E-04 | -1.0236E-04 | 0 |
| 4 | -78.353 | -2.3947E-02 | 1.6162E-02 | 3.7462E-03 | -6.2693E-03 | 2.1063E-03 | -2.5012E-04 | 0 |
| 5 | -1.6827 | -1.0088E-02 | 2.1448E-02 | -2.3871E-03 | -1.4936E-03 | 3.1563E-04 | 0 | 0 |
| 6 | 26.884 | -1.9569E-03 | 5.3194E-03 | 3.8794E-03 | -2.6605E-03 | 6.4124E-04 | -6.4388E-05 | 0 |
| 7 | 62.618 | -1.0129E-03 | 4.998E-03 | 2.1411E-03 | -1.3415E-03 | 3.5851E-04 | -4.8252E-05 | 0 |
| 8 | 22.077 | 5.0144E-04 | 4.6541E-04 | 5.5222E-06 | 0 | 0 | 0 | 0 |
| 9 | 11.334 | 7.4208E-04 | 8.8773E-05 | 0 | 0 | 0 | 0 | 0 |
| 10 | 6.192 | -2.9928E-02 | -3.1683E-03 | 2.5016E-03 | -4.0331E-04 | 1.3479E-05 | 2.7139E-06 | -1.2225E-07 |
| 11 | 0.95456 | -4.0209E-02 | 3.2127E-03 | 9.6653E-04 | -3.1184E-04 | 3.7544E-05 | -2.1447E-06 | 4.7091E-08 |
| 12 | -50.754 | -1.9647E-02 | 7.69E-03 | -1.4406E-03 | 1.5382E-04 | -9.9307E-06 | 3.4577E-07 | -5.3157E-09 |
| 13 | 90 | -2.0453E-02 | 6.4154E-03 | -1.013E-03 | 9.0971E-05 | -4.9274E-06 | 1.4562E-07 | -1.7985E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.18 | mm | 0.0447 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.65 | mm | 0.0372 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.18 | mm | 0.0494 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 116 | mm | 0.928 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -52.36 | mm | 0.419 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.82 | mm | 0.0706 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 21.67 | mm | 0.173 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
