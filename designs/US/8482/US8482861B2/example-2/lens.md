# Zoom lens, 7 elements, 4.12 to 15.7 mm, f/2.88 to 5.96

- lens: US8482861B2/example-2
- source: US8482861B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.12 to 15.7
- f_number: 2.88 to 5.96
- half_field_deg: 43.28 to 13.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 7 elements and 7 aspheric surfaces. The focal length is 4.12 to 15.7 mm at
f/2.88 to 5.96, with a half field of 43.28 to 13.88 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.12 | 2.88 | 43.28 | 17.45 | 2.6 | 1.5 | 2.76 |
| 2 | 9.71 | 4.23 | 21.78 | 4.13 | 5.58 | 3.24 | 3.16 |
| 3 | 15.7 | 5.96 | 13.88 | 1.21 | 7.64 | 7.18 | 2.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -83.162 | 1.1 | 1.864 / 40.6 | element 1 |
| 2 | 5.728 | 2.55 | air | asphere |
| 3 | 17.292 | 1.8 | 2.0196 / 21.5 | element 2, asphere |
| 4 | 136.719 | d4 | air |  |
| 5 | 6.51 | 1.4 | 1.76802 / 49.2 | element 3, asphere, stop |
| 6 | 9.427 | 0.3 | air |  |
| 7 | 4.614 | 1.5 | 1.59201 / 67 | element 4 |
| 8 | -17.184 | 0.1 | air |  |
| 9 | 10.274 | 0.6 | 1.84666 / 23.8 | element 5 |
| 10 | 4.17 | d10 | air | asphere |
| 11 | -27.567 | 0.8 | 1.73077 / 40.5 | element 6, asphere |
| 12 | 29.117 | d12 | air | asphere |
| 13 | 69.054 | 1.8 | 1.7725 / 49.6 | element 7, asphere |
| 14 | -12.263 | d14 | air |  |
| 15 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.62 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.23375 | 3.02144E-04 | -1.38956E-06 | 2.40245E-07 | -4.44506E-09 |
| 3 | 0 | 7.97369E-05 | 1.31876E-07 | 7.57281E-08 | -9.26333E-10 |
| 5 | -0.277657 | -2.24254E-04 | -3.1852E-06 | -3.74995E-06 | 1.40566E-07 |
| 10 | 0 | 2.33025E-03 | 2.61664E-04 | -1.74301E-05 | 7.05706E-06 |
| 11 | 0 | 1.51189E-03 | -1.90729E-04 | 2.11061E-05 | -1.48722E-06 |
| 12 | 0 | 2.19812E-03 | -1.6562E-04 | 1.47354E-05 | -1.01551E-06 |
| 13 | 0 | -7.28085E-05 | 1.34401E-05 | -8.22095E-07 | 1.61288E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.12 | mm | 0.0165 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.32 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 9.71 | mm | 0.0388 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 15.7 | mm | 0.0628 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it belongs to the second lens unit. The printed entrance pupil position
  (6.63, 4.29, 3.30 mm behind the first surface) puts it at surface 5 at all three positions.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
