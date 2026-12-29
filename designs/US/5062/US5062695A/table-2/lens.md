# Zoom projection lens, 10 elements, 100 to 62.5 mm

- lens: US5062695A/table-2
- source: US5062695A
- example: Table 2, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 100 to 62.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: -0.111 to -0.062

## Description

A zoom projection lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for use
in a microfilm projection apparatus". It has 10 elements with spherical surfaces only. The focal
length is 100 to 62.5 mm, at a magnification of -0.111 to -0.062. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d5 | d15 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 100 | not given | not given | 1055.795 | -0.111111 | 0 | 9.42 | 33.54 | 0.041512 |
| 2 | 79.7 | not given | not given | 1052.082 | -0.083333 | 10.82 | 7.48 | 24.66 | 0.063938 |
| 3 | 62.5 | not given | not given | 1056.094 | -0.0625 | 21.35 | 9.16 | 12.45 | 0.042571 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.89 | 1.98 | 1.6195 / 43.1 | element 1 |
| 2 | 44.62 | 1.38 | air |  |
| 3 | -220.52 | 1.81 | 1.72 / 50.3 | element 2 |
| 4 | 28.27 | 0.49 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 25.64 | 5.73 | 1.4931 / 83.6 | element 3 |
| 7 | -76.79 | 0.81 | air |  |
| 8 | 29.67 | 3.71 | 1.4875 / 70.4 | element 4 |
| 9 | 7022.96 | 0.54 | air |  |
| 10 | 26.65 | 3.5 | 1.4875 / 70.4 | element 5 |
| 11 | 88.13 | 2.7 | air |  |
| 12 | -39.49 | 6.72 | 1.8075 / 35.4 | element 6 |
| 13 | 19.38 | 3.62 | air |  |
| 14 | 102.01 | 3.56 | 1.62 / 36.3 | element 7 |
| 15 | -36.49 | d15 | air |  |
| 16 | -24.39 | 2.09 | 1.7725 / 49.8 | element 8 |
| 17 | 80.67 | 1.36 | air |  |
| 18 | 63.51 | 3.66 | 1.6129 / 37 | element 9 |
| 19 | -405.29 | 2.73 | air |  |
| 20 | 77.85 | 3.87 | 1.6129 / 37 | element 10 |
| 21 | -142.67 | d21 | air |  |
| 22 | infinity | 3.14 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Table 2 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.111111 |  | 0.00111 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 79.7 | mm | 0.319 | printed | lens table of Table 2 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.083333 |  | 0.000833 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 62.5 | mm | 0.25 | printed | lens table of Table 2 in text.md |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.0625 |  | 0.000625 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object: the screen, on the enlargement side. Its distance is not printed; it is calculated from
  the printed magnifications of 1/9, 1/12 and 1/16.
