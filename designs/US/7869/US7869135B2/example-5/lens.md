# Zoom lens, 10 elements, 18.56 to 53.4 mm, f/3.63 to 5.86

- lens: US7869135B2/example-5
- source: US7869135B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.56 to 53.4
- f_number: 3.63 to 5.86
- half_field_deg: 36.3 to 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements and 2 aspheric surfaces. The focal length is 18.56 to 53.4 mm at
f/3.63 to 5.86, with a half field of 36.3 to 14.3 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 18.56 | 3.63 | 36.3 | 30.32 | 2.56 | 9.43 | 34.830455 |
| 2 | 35.01 | 4.62 | 21.3 | 9.95 | 6.68 | 5.31 | 49.072261 |
| 3 | 53.4 | 5.86 | 14.3 | 2.84 | 9.66 | 2.32 | 65.53708 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 1.5 | 1.712995 / 53.9 | element 1 |
| 2 | 13.983 | 5.5 | air |  |
| 3 | -130.422 | 1.2 | 1.58 / 52 | element 2 |
| 4 | 26.854 | 0.15 | air | asphere |
| 5 | 20.407 | 3.1 | 1.84666 / 23.9 | element 3 |
| 6 | 43.18 | d6 | air |  |
| 7 | 111.324 | 1.7 | 1.517417 / 52.4 | element 4 |
| 8 | -40.621 | 0.6 | air |  |
| 9 | infinity | 5.52 | air | stop |
| 10 | 16.735 | 0.8 | 1.84666 / 23.9 | element 5 |
| 11 | 11.736 | 4.5 | 1.48749 / 70.2 | element 6 |
| 12 | -51.155 | d12 | air |  |
| 13 | -30.994 | 0.75 | 1.625882 / 35.7 | element 7 |
| 14 | 10.339 | 2.6 | 1.740769 / 27.8 | element 8 |
| 15 | 34.587 | d15 | air |  |
| 16 | -39.73 | 1.47 | 1.58306 / 30.2 | element 9 |
| 17 | -62.63 | 0.09 | air | asphere |
| 18 | -254.157 | 3.4 | 1.51633 / 64.1 | element 10 |
| 19 | -18.291 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | -3.62754E-06 | 6.47274E-08 | -1.3922E-09 | 6.95422E-12 | 0 |
| 17 | 0 | 3.46999E-05 | 3.58952E-07 | -5.442E-09 | 3.00264E-11 | 4.77554E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.56 | mm | 0.0742 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 35.01 | mm | 0.14 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
