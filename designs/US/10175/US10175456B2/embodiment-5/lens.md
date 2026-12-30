# Miniature camera lens, 6 elements, 5.23 mm, f/2.6

- lens: US10175456B2/embodiment-5
- source: US10175456B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.23
- f_number: 2.6
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 5.23 mm at f/2.6, with a half field of 26 degrees.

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
- Half field: 26.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.393 | 0.783 | 1.544 / 55.9 | element 1, asphere |
| 2 | 35.212 | 0.049 | air | asphere |
| 3 | infinity | 0.172 | air | stop |
| 4 | -3.833 | 0.21 | 1.66 / 20.4 | element 2, asphere |
| 5 | 14.458 | 0.082 | air | asphere |
| 6 | 3.346 | 0.25 | 1.584 / 28.2 | element 3, asphere |
| 7 | 3.316 | 0.969 | air | asphere |
| 8 | -107.709 | 0.268 | 1.639 / 23.3 | element 4, asphere |
| 9 | 11.162 | 0.298 | air | asphere |
| 10 | -5.221 | 0.255 | 1.544 / 55.9 | element 5, asphere |
| 11 | 7.137 | 0.05 | air | asphere |
| 12 | 4.016 | 0.618 | 1.66 / 20.4 | element 6, asphere |
| 13 | 13.049 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.507 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.53086 | 1.9494E-02 | 1.9124E-02 | -1.4705E-02 | 1.3131E-02 | -9.915E-04 | 0 | 0 |
| 2 | -90 | 9.1857E-02 | -1.0094E-01 | 5.3492E-02 | 2.2665E-02 | -2.9512E-02 | 0 | 0 |
| 4 | -25.54 | 4.9084E-01 | -1.1118E+00 | 1.82E+00 | -1.6416E+00 | 5.6303E-01 | 0 | 0 |
| 5 | -41.532 | 5.1046E-01 | -1.0183E+00 | 1.2812E+00 | 8.3516E-01 | -1.6746E+00 | 0 | 0 |
| 6 | -78.966 | 9.2694E-02 | -5.2109E-01 | 1.0336E+00 | 5.801E-01 | -1.2598E+00 | 0 | 0 |
| 7 | -8.7229 | -1.453E-01 | 3.2259E-01 | -4.1866E-01 | 8.508E-01 | -5.785E-01 | 0 | 0 |
| 8 | 90 | -3.0806E-01 | 1.3039E-01 | -1.5145E-01 | -3.6933E-04 | 2.6408E-02 | 1.3808E-02 | 0 |
| 9 | -37.486 | -3.3256E-01 | 2.0325E-01 | -1.5185E-01 | 5.795E-02 | -4.3153E-03 | 5.0463E-04 | 0 |
| 10 | -9.1374 | -1.2676E-01 | -5.1808E-02 | 1.6546E-01 | -1.1539E-01 | 3.2723E-02 | -3.1567E-03 | 0 |
| 11 | -75.5 | -5.5175E-02 | -4.9383E-02 | 6.4845E-02 | -3.3073E-02 | 7.8913E-03 | -7.6418E-04 | 0 |
| 12 | -34.12 | -4.9475E-02 | -3.0151E-03 | 1.1448E-02 | -4.938E-03 | 1.219E-03 | -1.8452E-04 | 1.2192E-05 |
| 13 | -87.23 | -7.7527E-02 | 3.2264E-02 | -8.9846E-03 | 6.9144E-04 | 3.8325E-04 | -1.0581E-04 | 7.7559E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.23 | mm | 0.0209 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.65 | mm | 0.0212 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.57 | mm | 0.0366 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 303.74 | mm | 2.43 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.82 | mm | 0.127 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.51 | mm | 0.0441 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.56 | mm | 0.0685 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A16 of surfaces 11, 12 are
  placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
