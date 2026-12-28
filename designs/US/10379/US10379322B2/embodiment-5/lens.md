# Miniature camera lens, 5 elements, 9.58 mm, f/2.8

- lens: US10379322B2/embodiment-5
- source: US10379322B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.58
- f_number: 2.8
- half_field_deg: 18.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 9.58 mm at f/2.8, with a half field of 18.3 degrees.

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
- Half field: 18.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | 1.517 / 64.2 |  |
| 2 | infinity | 0.5 | air |  |
| 3 | 2.934 | 0.643 | 1.511 / 56.8 | element 1, asphere |
| 4 | 12.05 | 0.174 | air | asphere |
| 5 | infinity | 0.236 | air | stop |
| 6 | -5.806 | 0.329 | 1.584 / 28.2 | element 2, asphere |
| 7 | 2.755 | 0.381 | air | asphere |
| 8 | infinity | 0.132 | air |  |
| 9 | 2.654 | 0.956 | 1.582 / 30.2 | element 3, asphere |
| 10 | -6.186 | 0.04 | air | asphere |
| 11 | -15.509 | 0.557 | 1.544 / 56 | element 4, asphere |
| 12 | -2.717 | 0.04 | air | asphere |
| 13 | 10.769 | 0.533 | 1.582 / 30.2 | element 5, asphere |
| 14 | 1.81 | 2 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 4.711 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.30262 | 2.6338E-03 | 3.2838E-03 | -3.5323E-03 | 1.0837E-03 | -2.1761E-04 | 0 | 0 |
| 4 | 37.625 | 1.084E-02 | -1.8539E-03 | 1.7259E-03 | -1.7168E-03 | 2.0547E-04 | 0 | 0 |
| 6 | -69.116 | -1.1576E-01 | 1.4038E-01 | -8.1923E-02 | 2.6572E-02 | -4.6672E-03 | 3.4413E-04 | 0 |
| 7 | -7.6162 | -1.2401E-01 | 1.2857E-01 | -5.45E-02 | 5.9707E-03 | 3.077E-03 | -1.0858E-03 | 1.0088E-04 |
| 9 | -2.6257 | -4.8513E-02 | -3.219E-03 | 2.5186E-02 | -1.5418E-02 | 4.2983E-03 | -5.5767E-04 | 2.6189E-05 |
| 10 | -71.547 | 3.3808E-02 | -1.1703E-01 | 1.2602E-01 | -6.8496E-02 | 2.0552E-02 | -3.3104E-03 | 2.2923E-04 |
| 11 | -17.768 | 8.1615E-02 | -1.5104E-01 | 1.4068E-01 | -6.7438E-02 | 1.7202E-02 | -2.343E-03 | 1.3949E-04 |
| 12 | -24.051 | 5.8058E-03 | -7.5513E-02 | 1.0399E-01 | -6.3171E-02 | 1.9799E-02 | -3.2087E-03 | 2.1371E-04 |
| 13 | 21.332 | 5.4692E-02 | -1.7148E-01 | 2.242E-01 | -1.5597E-01 | 5.9261E-02 | -1.1656E-02 | 9.3028E-04 |
| 14 | -10.18 | 9.6458E-02 | -1.4123E-01 | 1.499E-01 | -1.0373E-01 | 4.2505E-02 | -9.2926E-03 | 8.3277E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.58 | mm | 0.0383 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.41 | mm | 0.0593 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.15 | mm | 0.0252 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.32 | mm | 0.0266 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.96 | mm | 0.0477 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.82 | mm | 0.0306 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
