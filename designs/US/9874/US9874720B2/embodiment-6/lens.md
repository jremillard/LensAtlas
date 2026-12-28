# Miniature camera lens, 5 elements, 3.95 mm, f/2.02

- lens: US9874720B2/embodiment-6
- source: US9874720B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.95
- f_number: 2.02
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system, image
capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.95 mm at f/2.02, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.346 | air | stop |
| 2 | 1.426 | 0.579 | 1.544 / 55.9 | element 1, asphere |
| 3 | 15.353 | 0.047 | air | asphere |
| 4 | -19.744 | 0.23 | 1.639 / 23.5 | element 2, asphere |
| 5 | 5.253 | 0.328 | air | asphere |
| 6 | -76.767 | 0.277 | 1.639 / 23.5 | element 3, asphere |
| 7 | -79.794 | 0.49 | air | asphere |
| 8 | 2.769 | 0.309 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.143 | 0.39 | air | asphere |
| 10 | 1.678 | 0.784 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.467 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.446 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.3333 | 2.099E-01 | -9.1657E-02 | -6.0971E-02 | 1.8782E-01 | -1.415E-01 | 0 | 0 |
| 3 | 89.974 | -1.5946E-01 | 2.7404E-01 | -1.9011E-01 | -2.4774E-02 | 2.552E-02 | 0 | 0 |
| 4 | -20.38 | -1.5129E-01 | 5.03E-01 | -5.3516E-01 | 2.7932E-01 | -3.4423E-02 | 0 | 0 |
| 5 | -47.812 | -7.5717E-04 | 2.5584E-01 | -3.0336E-01 | 1.1715E-01 | 8.4389E-02 | 0 | 0 |
| 6 | 36.034 | -2.0766E-01 | -1.2692E-01 | 6.1528E-01 | -1.3369E+00 | 1.4429E+00 | -4.7633E-01 | 0 |
| 7 | 53.708 | -2.1495E-01 | 1.2685E-01 | -2.8129E-01 | 5.5123E-01 | -5.1325E-01 | 2.5566E-01 | 0 |
| 8 | -86.375 | 4.5197E-02 | -1.5434E-01 | 5.9273E-02 | 2.9224E-03 | -2.7028E-02 | 9.9601E-03 | 0 |
| 9 | -63.459 | -3.0688E-02 | 1.3038E-02 | -5.1358E-02 | 3.8419E-02 | -1.5065E-02 | 3.5363E-03 | -3.8659E-04 |
| 10 | -14.849 | -1.7798E-01 | 6.2494E-02 | -1.0083E-02 | 1.5161E-03 | -3.4749E-04 | 5.2432E-05 | -2.9969E-06 |
| 11 | -5.5715 | -1.209E-01 | 6.2092E-02 | -2.6913E-02 | 7.6184E-03 | -1.3038E-03 | 1.2102E-04 | -4.6075E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.95 | mm | 0.0158 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.85 | mm | 0.0228 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.47 | mm | 0.0518 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3284.25 | mm | 26.3 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -18.36 | mm | 0.147 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 74.22 | mm | 0.594 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
