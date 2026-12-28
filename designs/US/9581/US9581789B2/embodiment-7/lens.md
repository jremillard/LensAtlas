# Miniature camera lens, 5 elements, 5.6 mm, f/3.2

- lens: US9581789B2/embodiment-7
- source: US9581789B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.6
- f_number: 3.2
- half_field_deg: 21.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.6 mm at f/3.2, with a half field of 21.5 degrees.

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
- Half field: 21.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.442 | 0.788 | 1.544 / 55.9 | element 1, asphere |
| 2 | -29.749 | 0.04 | air | asphere |
| 3 | -10.288 | 0.3 | 1.64 / 23.3 | element 2, asphere |
| 4 | -9.231 | 0 | air | asphere |
| 5 | infinity | 0.23 | air | stop |
| 6 | -2.086 | 0.95 | 1.65 / 21.4 | element 3, asphere |
| 7 | -5.508 | 0.031 | air | asphere |
| 8 | 21.019 | 0.18 | 1.544 / 55.9 | element 4, asphere |
| 9 | 5.513 | 1.077 | air | asphere |
| 10 | -2.118 | 0.394 | 1.544 / 55.9 | element 5, asphere |
| 11 | -5.605 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.753 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.7127 | 2.5847E-01 | -2.4854E-01 | 2.4517E-01 | -1.9644E-01 | 9.1573E-02 | -2.7622E-02 |
| 2 | -52.281 | -1.0151E-01 | 1.2157E-01 | -3.7558E-02 | -8.1387E-02 | 5.2471E-02 | -8.7886E-03 |
| 3 | 90 | -2.6998E-02 | 1.5718E-01 | 6.1159E-01 | -2.5595E+00 | 3.514E+00 | -1.7306E+00 |
| 4 | 88.287 | 9.6634E-02 | -5.7996E-02 | 1.0863E+00 | -5.3241E+00 | 9.3055E+00 | -6.0383E+00 |
| 6 | -13.85 | -1.5136E-01 | 1.2834E-01 | -4.672E-01 | 8.6315E-01 | -1.0375E+00 | 0 |
| 7 | -90 | -3.4674E-01 | 1.4297E+00 | -3.6383E+00 | 4.903E+00 | -2.4175E+00 | 0 |
| 8 | -90 | -2.55E-01 | 1.1732E+00 | -2.7297E+00 | 1.7106E+00 | 1.699E+00 | -1.7889E+00 |
| 9 | -26.543 | 1.6162E-01 | 1.9118E-01 | -9.5181E-01 | 1.1926E+00 | -6.6192E-01 | 1.4074E-01 |
| 10 | -18.953 | -1.8816E-01 | 1.7532E-01 | -5.4352E-02 | 1.4108E-03 | -1.8336E-03 | 1.139E-03 |
| 11 | -75.487 | -8.2623E-02 | 1.7771E-02 | 1.4054E-02 | -9.8563E-03 | 1.7924E-03 | -1.3997E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.6 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 126.39 | mm | 1.01 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.8 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.79 | mm | 0.11 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.52 | mm | 0.0522 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
