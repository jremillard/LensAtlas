# Zoom lens, 6 elements, 39.2 to 106.9 mm, f/3.7 to 10.1

- lens: US5777800A/example-2
- source: US5777800A
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.2 to 106.9
- f_number: 3.7 to 10.1
- half_field_deg: 28.15 to 11.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 6 elements and 4 aspheric
surfaces. The focal length is 39.2 to 106.9 mm at f/3.7 to 10.1, with a half field of 28.15 to 11.45
degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 39.2 | 3.7 | 28.15 | 14.44 | 7.526253 |
| 2 | 64.6 | 6.1 | 18.45 | 7.51 | 28.512593 |
| 3 | 106.9 | 10.1 | 11.45 | 3.3 | 63.278906 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.80518 / 25.4 | element 1 |
| 2 | 116.889 | 0.6 | air |  |
| 3 | 22.993 | 1.95 | 1.583 / 30 | element 2, asphere |
| 4 | 22.275 | 8.53 | air | asphere |
| 5 | 37.773 | 2.78 | 1.834 / 37.2 | element 3 |
| 6 | 16.795 | 3.68 | 1.56883 / 56.3 | element 4 |
| 7 | -16.677 | d7 | air |  |
| 8 | -86.213 | 2.75 | 1.583 / 30 | element 5, asphere |
| 9 | -56.911 | 7.1 | air | asphere |
| 10 | -11.166 | 1.5 | 1.72916 / 54.7 | element 6 |
| 11 | -40.221 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 3.0714 | -5.2676E-05 | -3.3138E-07 | -6.4284E-09 | 0 | 0 |
| 4 | 2.4925 | 8.3315E-06 | 1.1355E-07 | -7.6592E-09 | 0 | 0 |
| 8 | 0.041873 | 3.8221E-05 | 1.83E-07 | -8.2327E-10 | 1.3128E-11 | 1.2224E-13 |
| 9 | 0.027992 | -5.3636E-06 | -1.5567E-07 | -7.5081E-11 | 3.0728E-12 | 6.8031E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.2 | mm | 0.157 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.2 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 64.6 | mm | 0.258 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.2 | mm | 0.129 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 106.9 | mm | 0.428 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.2 | mm | 0.289 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 7.52625),
  `bf_2` (calculated 28.5126), `bf_3` (calculated 63.2789). The patent means something else, or the
  number was misread.
