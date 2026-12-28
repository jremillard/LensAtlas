# Wide-angle lens, 6 elements, 1.29 mm, f/2.45

- lens: US9791670B2/embodiment-7
- source: US9791670B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.29
- f_number: 2.45
- half_field_deg: 53.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens, image capturing
device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is 1.29
mm at f/2.45, with a half field of 53.6 degrees.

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
- Half field: 53.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.053 | 0.419 | 1.639 / 23.5 | element 1, asphere |
| 2 | 0.523 | 0.645 | air | asphere |
| 3 | 0.954 | 0.372 | 1.639 / 23.5 | element 2, asphere |
| 4 | 1.092 | 0.179 | air | asphere |
| 5 | infinity | 0.015 | air | stop |
| 6 | -24.558 | 0.388 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.906 | 0.03 | air | asphere |
| 8 | 64.598 | 0.627 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.836 | 0.088 | air | asphere |
| 10 | -0.8 | 0.255 | 1.639 / 23.5 | element 5, asphere |
| 11 | 64.792 | 0.234 | air | asphere |
| 12 | 0.866 | 0.508 | 1.544 / 55.9 | element 6, asphere |
| 13 | 6.981 | 0.4 | air | asphere |
| 14 | infinity | 0.175 | 1.517 / 64.2 |  |
| 15 | infinity | 0.165 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.79961 | 2.6704E-01 | -3.2493E-01 | 1.0129E-01 | -3.8568E-03 | 2.4739E-04 | 0 | 0 |
| 2 | -0.92372 | 1.0873E+00 | -2.7674E+00 | 4.0804E+00 | -4.7303E+00 | 2.1348E+00 | 0 | 0 |
| 3 | -0.46981 | 1.8226E-01 | -3.286E-01 | 1.8865E+00 | -2.4587E+00 | -8.24E+00 | 0 | 0 |
| 4 | -2.0572 | 7.4636E-01 | 2.9591E+00 | -9.2903E+00 | 6.0727E+01 | 4.6348E-11 | 0 | 0 |
| 6 | 90 | -1.9195E-01 | 4.1991E-01 | -8.4388E+00 | 6.1832E+01 | 5.9171E-10 | 0 | 0 |
| 7 | -3.019 | -8.2824E-01 | 1.7562E+00 | -1.5303E+01 | 2.9506E+01 | 1.0882E-09 | 0 | 0 |
| 8 | -90 | -8.8337E-02 | 7.7324E-01 | -5.8411E+00 | 8.14E+00 | -4.1564E-09 | 0 | 0 |
| 9 | -0.20058 | 5.8338E-01 | -4.6822E+00 | 1.5718E+01 | -2.7369E+01 | 1.9704E+01 | 0 | 0 |
| 10 | -0.1641 | 6.6686E-01 | -2.4441E+00 | 3.9527E+00 | -7.9834E-01 | -1.2242E-08 | 0 | 0 |
| 11 | -10.507 | -9.5887E-01 | 3.8936E+00 | -9.1121E+00 | 1.2486E+01 | -8.9961E+00 | 2.6433E+00 | 0 |
| 12 | -8.7735 | 3.3671E-01 | -2.0298E+00 | 3.6087E+00 | -3.4418E+00 | 1.6617E+00 | -3.1052E-01 | 0 |
| 13 | 4.1138 | 1.0091E+00 | -2.9874E+00 | 4.2223E+00 | -3.567E+00 | 1.7981E+00 | -5.0383E-01 | 6.0912E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.29 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.35 | mm | 0.0188 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.76 | mm | 0.0461 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.72 | mm | 0.0138 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.52 | mm | 0.0122 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.23 | mm | 0.00984 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.76 | mm | 0.0141 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
