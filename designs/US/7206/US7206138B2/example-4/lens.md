# Zoom lens, 7 elements, 5.9 to 17.4 mm, f/2.95 to 5.25

- lens: US7206138B2/example-4
- source: US7206138B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 17.4
- f_number: 2.95 to 5.25
- half_field_deg: 32.45 to 11.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system
incorporating the same". It has 7 elements and 4 aspheric surfaces. The focal length is 5.9 to 17.4
mm at f/2.95 to 5.25, with a half field of 32.45 to 11.55 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 |
|---|---|---|---|---|---|
| 1 | 5.9 | 2.95 | 32.45 | 15.13 | 5.07 |
| 2 | 10 | 3.77 | 19.65 | 6.78 | 8.66 |
| 3 | 17.4 | 5.25 | 11.55 | 1.67 | 15.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.1644 | 0.8 | 1.80642 / 34.97 | element 1 |
| 2 | 8.0692 | 0.7 | air |  |
| 3 | 13.5781 | 1 | 1.5112 / 55.88 | element 2, asphere |
| 4 | 5.7958 | 1.74 | air | asphere |
| 5 | 7.416 | 2.4 | 1.81264 / 25.42 | element 3 |
| 6 | 13.1873 | d6 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 7.6494 | 2.48 | 1.52033 / 58.9 | element 4, asphere |
| 9 | -10.897 | 0.2 | air |  |
| 10 | 4.8124 | 1.88 | 1.48915 / 70.23 | element 5 |
| 11 | 9.0693 | 0.8 | 1.85504 / 23.78 | element 6 |
| 12 | 3.5314 | d12 | air |  |
| 13 | 102.0425 | 2.16 | 1.5112 / 55.88 | element 7, asphere |
| 14 | -10.8957 | 1.1 | air |  |
| 15 | infinity | 0.96 | 1.54979 / 62.84 |  |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | 0.5 | 1.51825 / 64.14 |  |
| 18 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.13E-03 | -2.41E-05 | 4.62E-07 |
| 4 | 0 | 1.08E-03 | -2.8E-05 | 2.45E-07 |
| 8 | -2.3651 | -1.18E-05 | -9.11E-06 | -2.32E-09 |
| 13 | 0 | -2.8E-04 | -2.14E-06 | 1.88E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 17.4 | mm | 0.0696 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
