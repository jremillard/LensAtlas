# Wide-angle lens, 5 elements, 1.88 mm, f/2.2

- lens: US9696519B1/embodiment-6
- source: US9696519B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.88
- f_number: 2.2
- half_field_deg: 64
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly,
image capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 1.88 mm at f/2.2, with a half field of 64 degrees.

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
- Half field: 64.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.929 | 0.3 | 1.544 / 55.9 | element 1, asphere |
| 2 | 90.818 | 0.551 | air | asphere |
| 3 | infinity | 0.025 | air | stop |
| 4 | 36.192 | 0.891 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.898 | 0.031 | air | asphere |
| 6 | 2.476 | 0.25 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.204 | 0.217 | air | asphere |
| 8 | -5.475 | 1.161 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.863 | 0.156 | air | asphere |
| 10 | 1.371 | 0.3 | 1.639 / 23.5 | element 5, asphere |
| 11 | 0.603 | 0.45 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.429 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -51.42 | 2.1127E-01 | -1.6122E-01 | 9.2565E-02 | -3.3359E-02 | 4.9157E-03 | 0 | 0 |
| 2 | 20 | 5.5573E-01 | -6.258E-01 | 7.4185E-01 | -3.945E-01 | 0 | 0 | 0 |
| 4 | -74.85 | -1.1867E-01 | -3.2695E-01 | 6.0112E-01 | -2.51E+00 | 0 | 0 | 0 |
| 5 | -1.3649 | -4.4062E-02 | 5.5863E-02 | -7.9819E-01 | 1.3323E+00 | -1.1085E+00 | 0 | 0 |
| 6 | -1.2954 | -3.9805E-01 | 3.9835E-01 | -2.4878E-01 | 3.6988E-02 | 1.6968E-02 | 0 | 0 |
| 7 | -1.5056 | -3.9659E-01 | 4.444E-01 | -3.1225E-01 | 1.2478E-01 | -2.2626E-02 | 4.535E-04 | 0 |
| 8 | -4.9986 | 3.0712E-01 | -4.2682E-01 | 4.462E-01 | -2.9023E-01 | 1.0817E-01 | -1.9819E-02 | 1.1733E-03 |
| 9 | -0.92503 | 3.3264E-01 | -4.0747E-01 | 3.6777E-01 | -2.1223E-01 | 7.2987E-02 | -1.0387E-02 | 0 |
| 10 | -15.125 | -2.29E-01 | 9.5703E-03 | 3.3828E-02 | -2.2585E-02 | 8.5888E-03 | -1.2336E-03 | 0 |
| 11 | -3.9176 | -2.1423E-01 | 1.4216E-01 | -7.1977E-02 | 2.465E-02 | -5.3438E-03 | 6.4719E-04 | -3.2311E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.88 | mm | 0.00752 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.21 | mm | 0.0417 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.62 | mm | 0.013 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.97 | mm | 0.0318 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.73 | mm | 0.0138 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.99 | mm | 0.0159 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A16 of surfaces 1, 2, 7,
  8, 11 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
