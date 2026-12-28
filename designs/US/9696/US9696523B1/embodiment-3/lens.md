# Miniature camera lens, 5 elements, 2.894 mm, f/2

- lens: US9696523B1/embodiment-3
- source: US9696523B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.894
- f_number: 2
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Newmax Technology Co., Ltd. from the patent "Optical imaging lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.894 mm at f/2, with a half field of
39.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air |  |
| 2 | infinity | -0.1 | air | stop |
| 3 | 1.597 | 0.634 | 1.544 / 56 | element 1, asphere |
| 4 | -3.077 | 0.026 | air | asphere |
| 5 | 7.474 | 0.24 | 1.651 / 21.5 | element 2, asphere |
| 6 | 1.559 | 0.297 | air | asphere |
| 7 | 3.889 | 0.246 | 1.651 / 21.5 | element 3, asphere |
| 8 | 4.304 | 0.175 | air | asphere |
| 9 | -2.362 | 0.676 | 1.544 / 56 | element 4, asphere |
| 10 | -0.674 | 0.142 | air | asphere |
| 11 | -72.042 | 0.404 | 1.535 / 56 | element 5, asphere |
| 12 | 0.775 | 0.284 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.167 |  |
| 14 | infinity | 0.471 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -12.558 | 3.3034E-01 | -7.346E-01 | 1.1805E+00 | -1.6647E+00 | 1.0684E+00 | -2.6268E-01 |
| 4 | -18.142 | 4.2063E-02 | -1.6975E-01 | -1.4745E+00 | 5.0018E+00 | -6.5507E+00 | 3.1525E+00 |
| 5 | 73.94 | 1.2696E-02 | 3.2336E-01 | -2.2612E+00 | 5.3587E+00 | -5.325E+00 | 1.8725E+00 |
| 6 | -6.3484 | -1.09E-03 | 7.3576E-01 | -2.0928E+00 | 3.3401E+00 | -2.3613E+00 | 6.4374E-01 |
| 7 | -75.202 | -7.697E-02 | -1.1819E+00 | 4.2373E+00 | -7.9795E+00 | 7.7685E+00 | -2.8429E+00 |
| 8 | 0.25509 | -4.034E-02 | -9.5486E-01 | 2.2527E+00 | -2.9951E+00 | 2.418E+00 | -8.2645E-01 |
| 9 | 3.3679 | 2.5517E-01 | -1.4262E-01 | -1.285E+00 | 3.1516E+00 | -2.5396E+00 | 6.8703E-01 |
| 10 | -4.8114 | -4.9189E-01 | 1.4053E+00 | -2.6957E+00 | 2.8666E+00 | -1.4614E+00 | 2.8086E-01 |
| 11 | -223.55 | -4.041E-02 | -1.9189E-01 | 2.1541E-01 | -9.124E-02 | 1.7874E-02 | -1.35E-03 |
| 12 | -6.5621 | -1.3418E-01 | 6.9369E-02 | -3.175E-02 | 9.107E-03 | -1.41E-03 | 1.42E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.894 | mm | 0.0116 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.021 | mm | 0.0162 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.041 | mm | 0.0243 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 49.622 | mm | 0.397 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.514 | mm | 0.0121 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.424 | mm | 0.0114 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated -3.07516), `f_element3` (calculated 50.218): printed
  about 1% short of the d-line value of the table (flint elements), as for a shorter reference
  wavelength.
