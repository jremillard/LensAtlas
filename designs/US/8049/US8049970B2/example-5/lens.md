# Zoom lens, 8 elements, 6.6 to 31.69 mm, f/3.83 to 6.12

- lens: US8049970B2/example-5
- source: US8049970B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.6 to 31.69
- f_number: 3.83 to 6.12
- half_field_deg: 31.575 to 6.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olmpus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 8 elements and 5 aspheric surfaces. The focal length is 6.6 to
31.69 mm at f/3.83 to 6.12, with a half field of 31.575 to 6.77 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.6 | 3.83 | 31.575 | 1.06 | 11.93 | 4.68 | 3.22 |
| 2 | 14.36 | 4.74 | 14.64 | 7.02 | 6.08 | 8.08 | 3.55 |
| 3 | 31.69 | 6.12 | 6.77 | 11.56 | 1.53 | 14.2 | 3.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.018 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 12.782 | 0.32 | air |  |
| 3 | 13.398 | 3 | 1.72916 / 54.68 | element 2 |
| 4 | -63631.002 | d4 | air |  |
| 5 | -21.481 | 1 | 1.80495 / 40.9 | element 3, asphere |
| 6 | 4.772 | 1.48 | air | asphere |
| 7 | 7.677 | 2.16 | 1.92286 / 18.9 | element 4 |
| 8 | 15.641 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 5.096 | 2.14 | 1.58313 / 59.38 | element 5, asphere |
| 11 | -14.327 | 0.1 | air | asphere |
| 12 | 13.093 | 1.41 | 1.6968 / 55.53 | element 6 |
| 13 | -13.093 | 0.84 | 1.68893 / 31.07 | element 7 |
| 14 | 4.197 | d14 | air |  |
| 15 | 11.69 | 2.29 | 1.52542 / 55.78 | element 8, asphere |
| 16 | -97.671 | d16 | air |  |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.089 | 5.95706E-04 | -1.00942E-05 | -1.8572E-08 | 1.76366E-09 |
| 6 | -0.296 | 1.25946E-04 | 2.71574E-05 | -1.58602E-06 | -2.36532E-08 |
| 10 | -0.166 | -4.0947E-04 | 8.52393E-05 | -5.52668E-06 | 1.68277E-06 |
| 11 | 0 | 1.12365E-03 | 1.22121E-04 | -8.47621E-06 | 3.05181E-06 |
| 15 | -1.49 | 5.63156E-05 | 1.24063E-05 | -7.62267E-07 | 1.77234E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.6 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 14.36 | mm | 0.0574 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 31.69 | mm | 0.127 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: d16 at position 2.** With the printed 3.55 the image lies 0.16 mm behind its place.
  With 3.71 it is right.
