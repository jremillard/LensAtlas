# Wide-angle lens, 4 elements, 2.33 mm, f/2.1

- lens: US11137574B2/embodiment-4
- source: US11137574B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.33
- f_number: 2.1
- half_field_deg: 47.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system, image
capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 2.33 mm at f/2.1, with a half field of 47.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.147 | 0.318 | 1.544 / 56 | element 1, asphere |
| 2 | 2.199 | 0.1 | air | asphere |
| 3 | infinity | 0.139 | air | stop |
| 4 | -2.347 | 0.2 | 1.66 / 20.4 | element 2, asphere |
| 5 | -2.626 | 0.299 | air | asphere |
| 6 | -3.182 | 0.526 | 1.544 / 56 | element 3, asphere |
| 7 | -0.815 | 0.1 | air | asphere |
| 8 | 2.635 | 0.276 | 1.607 / 26.6 | element 4, asphere |
| 9 | 1.064 | 0.369 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.821 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.13811 | 5.3226E-02 | 5.9767E-01 | -8.7037E-01 | 1.7958E-02 | 4.6638E+00 | 0 | 0 |
| 2 | -3.356 | 2.7159E-01 | -1.0941E+00 | 7.4633E+00 | -1.6055E+01 | 8.4728E+00 | 0 | 0 |
| 4 | 3.0062 | -2.2874E-01 | -1.3919E-01 | -1.0153E+00 | 6.2843E+00 | -2.2508E+01 | 0 | 0 |
| 5 | 6.7394 | -1.1344E-01 | 5.6693E-02 | -2.277E-01 | 1.968E+00 | -7.4476E+00 | 7.1444E+00 | 0 |
| 6 | 9.5125 | -8.4583E-02 | -6.2586E-02 | 4.0153E-01 | -3.7154E-02 | -2.7143E-01 | 1.771E-01 | 0 |
| 7 | -1.0036 | 1.7193E-01 | -3.413E-01 | 2.4412E-01 | -1.7821E-01 | 3.3867E-01 | 2.5605E-02 | -1.3997E-01 |
| 8 | -82.571 | 7.9393E-03 | -1.5692E-01 | 2.0693E-01 | -1.4714E-01 | 5.9182E-02 | -1.2077E-02 | 9.5024E-04 |
| 9 | -9.0403 | -5.772E-02 | 2.7466E-02 | -3.2114E-02 | 2.5975E-02 | -1.1824E-02 | 2.7324E-03 | -2.4636E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.33 | mm | 0.00932 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.98 | mm | 0.0318 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -46.83 | mm | 0.375 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.87 | mm | 0.015 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.15 | mm | 0.0252 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A14, A16 of surfaces 2, 5, 6,
  7, 8, 9 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
