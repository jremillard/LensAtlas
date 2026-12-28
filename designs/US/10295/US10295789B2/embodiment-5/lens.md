# Miniature camera lens, 4 elements, 5.2 mm, f/2.8

- lens: US10295789B2/embodiment-5
- source: US10295789B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.2
- f_number: 2.8
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Four-piece optical lens
system". It has 4 elements and 8 aspheric surfaces. The focal length is 5.2 mm at f/2.8, with a half
field of 23.2 degrees.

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
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.239 | air |  |
| 2 | infinity | -0.239 | air | stop |
| 3 | 1.355 | 1.006 | 1.535 / 55.6 | element 1, asphere |
| 4 | -33.748 | 0.028 | air | asphere |
| 5 | 15.261 | 0.21 | 1.65 / 21.4 | element 2, asphere |
| 6 | 2.241 | 0.907 | air | asphere |
| 7 | -2.739 | 0.317 | 1.65 / 21.4 | element 3, asphere |
| 8 | -1.575 | 0.066 | air | asphere |
| 9 | -1.789 | 0.202 | 1.535 / 55.6 | element 4, asphere |
| 10 | -79.955 | 1.39 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.459 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -3.4047 | 1.3735E-01 | -2.0241E-02 | -1.661E-01 | 3.025E-01 | -2.7985E-01 | 8.5099E-02 |
| 4 | -487 | -1.472E-01 | 1.5679E-01 | -6.2354E-01 | 1.2021E+00 | -1.0636E+00 | 3.4563E-01 |
| 5 | 339.64 | 8.2486E-02 | 1.1414E-01 | -5.9089E-01 | 6.2842E-01 | 5.6798E-01 | -9.2329E-01 |
| 6 | 6.9361 | 2.1675E-01 | -2.3891E-01 | 1.6923E+00 | -6.7964E+00 | 1.2967E+01 | -8.9346E+00 |
| 7 | 2.2952 | -7.2221E-02 | 4.1182E-01 | -3.4012E+00 | 8.9911E+00 | -1.0882E+01 | 4.9579E+00 |
| 8 | 0.69875 | 1.3081E-01 | 6.4333E-01 | -4.8961E+00 | 1.1011E+01 | -1.0332E+01 | 3.4883E+00 |
| 9 | 0.30992 | 7.2698E-03 | 2.1316E-01 | -3.0463E+00 | 7.7299E+00 | -7.3565E+00 | 2.3864E+00 |
| 10 | 449.32 | -1.9221E-01 | -3.4085E-02 | 2.74E-01 | -3.2619E-01 | 1.6734E-01 | -3.6132E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.2 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.45 | mm | 0.0196 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.03 | mm | 0.0322 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.1 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.41 | mm | 0.0273 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -4.06695): printed element focal length is about 1%
  short of the value from the table's index (V=21.4 element, probably another wavelength or rounded
  index).
