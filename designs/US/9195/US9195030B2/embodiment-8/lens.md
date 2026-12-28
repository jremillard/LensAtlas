# Miniature camera lens, 6 elements, 3.55 mm, f/2.45

- lens: US9195030B2/embodiment-8
- source: US9195030B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.55
- f_number: 2.45
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly,
imaging device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal length is
3.55 mm at f/2.45, with a half field of 39.7 degrees.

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
- Half field: 39.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.158 | air | stop |
| 2 | 1.545 | 0.228 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.563 | 0.142 | air | asphere |
| 4 | 1.768 | 0.511 | 1.544 / 55.9 | element 2, asphere |
| 5 | -100 | 0.188 | air | asphere |
| 6 | -4.514 | 0.342 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.732 | 0.083 | air | asphere |
| 8 | -1.001 | 0.478 | 1.639 / 23.5 | element 4, asphere |
| 9 | -2.737 | 0.17 | air | asphere |
| 10 | 2.424 | 0.506 | 1.607 / 26.6 | element 5, asphere |
| 11 | -16.291 | 0.573 | air | asphere |
| 12 | 10.996 | 0.381 | 1.583 / 30.2 | element 6, asphere |
| 13 | 1.593 | 0.5 | air | asphere |
| 14 | infinity | 0.175 | 1.517 / 64.2 |  |
| 15 | infinity | 0.329 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.97974 | -1.021E-01 | -4.692E-02 | 3.0832E-01 | -7.559E-01 | 7.4161E-01 | -3.031E-01 | 0 |
| 3 | -0.56645 | -1.9123E-01 | 1.0025E-01 | 1.5237E-02 | -2.7719E-01 | 3.2886E-01 | -2.2103E-01 | 0 |
| 4 | -6.9743 | -2.5447E-02 | -1.5606E-03 | -5.7169E-01 | 1.2499E+00 | -1.6522E+00 | 7.3139E-01 | 0 |
| 5 | 90 | -1.4095E-01 | -1.8539E-01 | 6.2672E-02 | -1.6014E-01 | 2.012E-01 | -3.3343E-02 | 0 |
| 6 | 2.4933 | -1.8706E-01 | 7.9731E-02 | -7.1721E-01 | 8.1414E-01 | 8.1855E-02 | -2.333E-01 | 0 |
| 7 | -3.2285 | -1.3029E-01 | 1.311E-01 | -4.3165E-01 | 6.6072E-01 | -4.4904E-01 | 1.3461E-01 | 0 |
| 8 | -1.4315 | 1.3615E-01 | -2.3628E-01 | 7.0165E-01 | -9.0176E-01 | 5.4971E-01 | -1.2838E-01 | 0 |
| 9 | -5.3727 | -5.1692E-02 | 4.0459E-02 | 8.6499E-02 | -4.5104E-02 | -4.114E-03 | 4.4537E-03 | 0 |
| 10 | -29.81 | 8.2345E-02 | -1.8539E-01 | 1.9357E-01 | -1.4274E-01 | 7.3143E-02 | -2.2542E-02 | 2.8785E-03 |
| 11 | 68.631 | 4.6788E-02 | 2.1497E-02 | -1.0702E-01 | 1.0222E-01 | -4.5443E-02 | 9.8321E-03 | -8.3982E-04 |
| 12 | 26.401 | -3.0454E-01 | 1.7035E-01 | -4.4281E-02 | -1.1869E-02 | 1.2309E-02 | -3.1321E-03 | 2.6606E-04 |
| 13 | -7.1445 | -1.6403E-01 | 8.7454E-02 | -2.991E-02 | 4.8354E-03 | 2.7079E-05 | -1.2253E-04 | 1.2138E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.55 | mm | 0.0142 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 45.26 | mm | 0.362 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.2 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.95 | mm | 0.0396 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.77 | mm | 0.0222 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.51 | mm | 0.0281 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.24 | mm | 0.0259 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
