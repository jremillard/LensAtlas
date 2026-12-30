# Wide-angle lens, 5 elements, 1.82 mm, f/2.24

- lens: US10359607B2/embodiment-4
- source: US10359607B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.82
- f_number: 2.24
- half_field_deg: 62.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens assembly,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.82 mm at f/2.24, with a half field of 62.4 degrees.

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
- Half field: 62.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.229 | 0.516 | 1.545 / 56.1 | element 1, asphere |
| 2 | 5.016 | 0.518 | air | asphere |
| 3 | infinity | -0.009 | air | stop |
| 4 | 2.97 | 1.083 | 1.545 / 56.1 | element 2, asphere |
| 5 | -0.941 | -0.278 | air | asphere |
| 6 | infinity | 0.308 | air |  |
| 7 | 2.425 | 0.25 | 1.66 / 20.4 | element 3, asphere |
| 8 | 1.199 | 0.325 | air | asphere |
| 9 | -2.053 | 0.68 | 1.545 / 56.1 | element 4, asphere |
| 10 | -1.011 | 0.398 | air | asphere |
| 11 | 1.381 | 0.32 | 1.66 / 20.4 | element 5, asphere |
| 12 | 0.8 | 0.5 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.274 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -56.078 | 1.6901E-01 | -1.0699E-01 | 5.9071E-02 | -2.1023E-02 | 4.0634E-03 | -4.2112E-04 | 0 |
| 2 | 20.401 | 6.2911E-01 | -1.2289E+00 | 5.5657E+00 | -1.5697E+01 | 2.53E+01 | -1.5607E+01 | 0 |
| 4 | 15.157 | -3.9526E-02 | -9.6677E-02 | 7.4654E-02 | -3.1159E+00 | 5.9623E+00 | 0 | 0 |
| 5 | -1.4206 | 2.5753E-03 | 1.3901E-01 | -3.227E-01 | -1.9345E-01 | 2.5777E-01 | 0 | 0 |
| 7 | -6.9364 | -4.1062E-01 | 6.8298E-01 | -8.6139E-01 | 5.4879E-01 | -2.9832E-01 | 2.7637E-02 | 0 |
| 8 | -2.0378 | -4.1928E-01 | 5.8782E-01 | -4.6498E-01 | 1.3963E-01 | 1.7798E-02 | -1.419E-02 | 0 |
| 9 | 0.90658 | 3.2165E-01 | -1.993E-01 | -4.4346E-03 | 3.8521E-01 | -4.8022E-01 | 2.4004E-01 | -4.4215E-02 |
| 10 | -1.0857 | 9.9196E-02 | -2.663E-02 | 6.6821E-02 | -7.4796E-02 | 7.2962E-02 | -3.4654E-02 | 5.6111E-03 |
| 11 | -7.9084 | -2.6324E-01 | 1.1566E-01 | -3.0701E-02 | -6.8566E-03 | 8.6504E-03 | -2.3082E-03 | 1.9964E-04 |
| 12 | -4.0507 | -2.067E-01 | 1.3903E-01 | -6.8257E-02 | 2.1889E-02 | -4.3604E-03 | 4.8222E-04 | -2.2272E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.82 | mm | 0.00728 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.53 | mm | 0.0282 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.45 | mm | 0.0116 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.91 | mm | 0.0313 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.69 | mm | 0.0295 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A14 of surfaces 5, 7 are placed
  where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
