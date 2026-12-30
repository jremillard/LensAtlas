# Zoom lens, 10 elements, 2.71 to 135.42 mm, f/1.85 to 6.4

- lens: US8964303B2/example-4
- source: US8964303B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.71 to 135.42
- f_number: 1.85 to 6.4
- half_field_deg: 17.16 to 0.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements and one aspheric surface. The focal length is 2.71 to 135.42 mm at
f/1.85 to 6.4, with a half field of 17.16 to 0.34 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 2.71 | 1.85 | 17.16 | 0.72 | 30.44 | 10.03 | 8.73 |
| 2 | 35.46 | 5.67 | 1.27 | 24.52 | 6.63 | 2.76 | 16 |
| 3 | 135.42 | 6.4 | 0.335 | 29.05 | 2.1 | 16.63 | 2.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.179 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 25.274 | 4.57 | 1.59282 / 68.6 | element 2 |
| 3 | -32112.229 | 0.17 | air |  |
| 4 | 25.339 | 2.35 | 1.713 / 53.9 | element 3 |
| 5 | 57.594 | d5 | air |  |
| 6 | 52.203 | 0.6 | 1.883 / 40.8 | element 4 |
| 7 | 4.873 | 3.08 | air |  |
| 8 | -18.143 | 0.6 | 1.804 / 46.6 | element 5 |
| 9 | 13.993 | 0.5 | air |  |
| 10 | 10.792 | 1.55 | 1.95906 / 17.5 | element 6 |
| 11 | 46.06 | d11 | air |  |
| 12 | infinity | 0.68 | air | stop |
| 13 | 12.9 | 0.83 | 2.0033 / 28.3 | element 7 |
| 14 | 10.182 | 2.69 | 1.4971 / 81.6 | element 8 |
| 15 | -27.582 | d15 | air | asphere |
| 16 | 9.961 | 0.6 | 2.0033 / 28.3 | element 9 |
| 17 | 6.685 | 2.67 | 1.48749 / 70.2 | element 10 |
| 18 | -18.101 | d18 | air |  |
| 19 | infinity | 1.63 | 1.51633 / 64.1 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 15 | -4.16607 | 9.93502E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.71 | mm | 0.0108 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 35.46 | mm | 0.142 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 135.42 | mm | 0.542 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 134.785). The
  patent means something else, or the number was misread.
