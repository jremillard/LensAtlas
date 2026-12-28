# Miniature camera lens, 6 elements, 4.61 mm, f/2.08

- lens: US10175456B2/embodiment-6
- source: US10175456B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.61
- f_number: 2.08
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.61 mm at f/2.08, with a half field of 35.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.285 | 0.506 | 1.545 / 56 | element 1, asphere |
| 2 | -31.909 | 0.052 | air | asphere |
| 3 | -4.152 | 0.22 | 1.66 / 20.4 | element 2, asphere |
| 4 | -14.528 | 0.03 | air | asphere |
| 5 | 3.059 | 0.496 | 1.544 / 55.9 | element 3, asphere |
| 6 | 11.462 | 0.276 | air | asphere |
| 7 | infinity | 0.73 | air | stop |
| 8 | -3.748 | 0.392 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.105 | 0.304 | air | asphere |
| 10 | -3.306 | 0.418 | 1.66 / 20.4 | element 5, asphere |
| 11 | -3.407 | 0.209 | air | asphere |
| 12 | -1.722 | 0.471 | 1.544 / 55.9 | element 6, asphere |
| 13 | 12.552 | 0.373 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.336 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.218 | 2.4076E-02 | -1.5399E-02 | -1.2409E-02 | 7.8124E-03 | -1.2255E-03 | 0 | 0 |
| 2 | -90 | 2.485E-02 | 2.0322E-02 | -3.4742E-02 | 1.4619E-02 | -2.1076E-03 | 0 | 0 |
| 3 | -29.459 | 7.4543E-02 | 2.1409E-02 | -2.6545E-02 | 8.5262E-03 | -6.042E-04 | 0 | 0 |
| 4 | 63.493 | 1.006E-01 | 9.873E-02 | -1.153E-01 | 5.0716E-02 | -5.7823E-03 | 0 | 0 |
| 5 | 3.274 | 6.1156E-03 | 2.0961E-01 | -2.4089E-01 | 1.4094E-01 | -3.3311E-02 | 0 | 0 |
| 6 | 82.506 | -2.4858E-02 | 2.1511E-02 | -2.0973E-02 | 1.3501E-02 | -7.2255E-03 | 0 | 0 |
| 8 | 12.939 | -7.2727E-02 | -3.6016E-03 | 3.5065E-02 | -4.0764E-01 | 5.3753E-01 | -2.3233E-01 | 0 |
| 9 | -5.5929 | -1.1794E-01 | -1.22E-02 | 1.176E-01 | -3.2232E-01 | 2.7543E-01 | -7.2952E-02 | 2.8798E-05 |
| 10 | 3.9602 | -6.0801E-02 | 6.5332E-02 | -9.5047E-02 | -2.2629E-03 | 1.4124E-02 | -2.3147E-03 | 0 |
| 11 | -0.017467 | -4.9286E-02 | 4.719E-02 | -4.8087E-02 | 1.245E-02 | -1.3432E-05 | -1.8602E-04 | 0 |
| 12 | -3.0508 | -1.778E-01 | 7.3597E-02 | 1.9986E-02 | -2.0304E-02 | 5.4648E-03 | -6.4691E-04 | 0 |
| 13 | -0.042505 | -1.2565E-01 | 6.4571E-02 | -3.0434E-02 | 1.0905E-02 | -2.5425E-03 | 3.2777E-04 | -1.7889E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.61 | mm | 0.0184 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.94 | mm | 0.0315 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.88 | mm | 0.071 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.52 | mm | 0.0602 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.14 | mm | 0.0651 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 263.05 | mm | 2.1 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.75 | mm | 0.022 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
