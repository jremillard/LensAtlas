# Zoom lens, 9 elements, 5.08 to 8.75 mm, f/3.26 to 4.19

- lens: US7885013B2/example-4
- source: US7885013B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.08 to 8.75
- f_number: 3.26 to 4.19
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 8 aspheric surfaces. The focal length is 5.08 to 8.75 mm at f/3.26
to 4.19. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.08 | 3.26 | not given | 0.18 | 16.03 | 2.8 | 4.06 |
| 2 | 8.75 | 4.19 | not given | 3.43 | 12.2 | 7.97 | 3.46 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.339 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 17.11 | 3.62 | 1.7725 / 49.6 | element 2 |
| 3 | -202.575 | d3 | air | asphere |
| 4 | -177.74 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 6.95 | 2.59 | air | asphere |
| 6 | -163.766 | 1.61 | 2.10225 / 16.79 | element 4 |
| 7 | -18.781 | 0.8 | 1.83481 / 42.71 | element 5 |
| 8 | 50.365 | d8 | air | asphere |
| 9 | infinity | 0.3 | air |  |
| 10 | 5.888 | 2.49 | 1.6935 / 53.21 | element 6, asphere |
| 11 | -20.595 | 0.13 | air | asphere |
| 12 | 5.424 | 1.46 | 1.497 / 81.54 | element 7 |
| 13 | 32.252 | 0.78 | 2.0033 / 28.27 | element 8 |
| 14 | 3.641 | d14 | air |  |
| 15 | 27.021 | 2.98 | 1.7433 / 49.33 | element 9, asphere |
| 16 | -14.981 | 0 | air | asphere |
| 17 | infinity | d17 | air |  |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.92624E-06 | -4.15511E-09 | -1.07707E-10 | 6.92597E-13 |
| 4 | 9.661 | -5.69038E-06 | -7.03182E-07 | 2.57624E-08 | -2.53661E-10 |
| 5 | 0.42 | 7.7142E-05 | 6.38529E-06 | -3.31172E-07 | 4.46651E-09 |
| 8 | -1.493 | -3.79273E-04 | -4.05713E-06 | 2.48706E-07 | -9.23062E-09 |
| 10 | 1.109 | -1.12706E-03 | -3.54246E-05 | -1.41383E-06 | -7.53254E-08 |
| 11 | -6.647 | 3.14775E-04 | -7.34049E-06 | 8.54655E-07 | 3.16244E-08 |
| 15 | 0 | 7.18255E-05 | -2.29705E-06 | 3.38066E-08 | 0 |
| 16 | 0 | 1.37632E-04 | -3.98775E-06 | 3.38066E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.08 | mm | 0.0203 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.52 | mm | 0.0221 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 8.75 | mm | 0.035 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.92 | mm | 0.0197 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 4.99195). The
  patent means something else, or the number was misread.
