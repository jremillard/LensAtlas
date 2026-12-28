# Zoom lens, 10 elements, 13.52 to 29.74 mm, f/4.61 to 5.65

- lens: US12809137B2/example-19
- source: US12809137B2
- example: Example 19, TABLE-US-00055 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.52 to 29.74
- f_number: 4.61 to 5.65
- half_field_deg: 51.1 to 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 10 elements and 6 aspheric surfaces. The focal length is 13.52 to 29.74
mm at f/4.61 to 5.65, with a half field of 51.1 to 23.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 13.52 | 4.61 | 51.1 | 29.64 | 1.94 | 3.44 | 7.51 |
| 2 | 20.05 | 5.12 | 34.6 | 13.67 | 3.53 | 3.16 | 9.53 |
| 3 | 29.74 | 5.65 | 23.5 | 1.6 | 6.51 | 3.33 | 9.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.6978 | 2.3375 | 1.77535 / 50.31 | element 1 |
| 2 | 13.0007 | 7.0841 | air |  |
| 3 | 74.6114 | 0.6249 | 1.804 / 46.53 | element 2 |
| 4 | 22.2594 | 3 | air |  |
| 5 | 17.1985 | 2.5663 | 1.66121 / 20.35 | element 3, asphere |
| 6 | 25.2829 | d6 | air | asphere |
| 7 | 33.8706 | 2.3497 | 1.77535 / 50.31 | element 4 |
| 8 | -59.518 | 1.4999 | air |  |
| 9 | infinity | 3.7499 | air | stop |
| 10 | 21.3144 | 3.7599 | 1.497 / 81.54 | element 5 |
| 11 | -10.093 | 0.7 | 1.95375 / 32.32 | element 6 |
| 12 | -36.5657 | 1.5362 | air |  |
| 13 | -694.2627 | 2.6262 | 1.54436 / 56.03 | element 7, asphere |
| 14 | -11.3668 | d14 | air | asphere |
| 15 | 1701.5868 | 1.2498 | 1.755 / 52.32 | element 8 |
| 16 | 10.555 | d16 | air |  |
| 17 | -34.5615 | 1.0002 | 1.66121 / 20.35 | element 9, asphere |
| 18 | -21.6811 | d18 | air | asphere |
| 19 | 65.6032 | 1.9762 | 1.48749 / 70.24 | element 10 |
| 20 | infinity | 10.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -3.3614432E-05 | 5.4657374E-10 | 1.1519429E-09 | -1.4673234E-11 | 0 |
| 6 | 0 | -4.7555765E-05 | 2.5790496E-07 | -1.6590025E-09 | -4.2867523E-12 | 0 |
| 13 | 0 | -1.1374329E-04 | -1.9066192E-06 | 1.2682754E-07 | -4.3172848E-09 | 0 |
| 14 | 0 | 4.8118646E-05 | -2.2282568E-06 | 1.1011527E-07 | -3.2591354E-09 | 0 |
| 17 | 0 | 2.6435091E-04 | 2.4866697E-06 | -1.6305953E-08 | -1.5353388E-09 | -1.39564E-14 |
| 18 | 0 | 2.2915341E-04 | 2.7876554E-07 | 5.9005483E-08 | -2.3247486E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.52 | mm | 0.0541 | printed | TABLE-US-00055 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.4 | mm | 0.051 | printed | TABLE-US-00055 or the text next to it |
| f_2 | focal length | position 2 | 20.05 | mm | 0.0802 | printed | TABLE-US-00055 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.4 | mm | 0.051 | printed | TABLE-US-00055 or the text next to it |
| f_3 | focal length | position 3 | 29.74 | mm | 0.119 | printed | TABLE-US-00055 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 10.4 | mm | 0.051 | printed | TABLE-US-00055 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- The asphere table prints only one A12 value (-1.39564E-14) for surfaces 17 and 18; it is given to
  surface 17. Which surface it belongs to cannot be told from the text.
