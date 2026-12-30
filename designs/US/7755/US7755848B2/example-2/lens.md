# Zoom lens, 9 elements, 6.62 to 44.43 mm, f/3.3 to 5.2

- lens: US7755848B2/example-2
- source: US7755848B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 44.43
- f_number: 3.3 to 5.2
- half_field_deg: 33.995 to 4.995
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 6.62 to
44.43 mm at f/3.3 to 5.2, with a half field of 33.995 to 4.995 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 3.3 | 33.995 | 0.65 | 14.54 | 2.92 | 5.3 |
| 2 | 16.93 | 4.42 | 12.92 | 7.25 | 7.88 | 8.74 | 5.33 |
| 3 | 44.43 | 5.2 | 4.995 | 13.64 | 1.67 | 13.42 | 3.14 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 221.686 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 45.779 | 0.1 | air |  |
| 3 | 20.719 | 3.15 | 1.6935 / 53.21 | element 2 |
| 4 | -37.693 | d4 | air | asphere |
| 5 | -16.878 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 6 | 11.006 | 0.87 | air | asphere |
| 7 | 16.621 | 2.01 | 1.92286 / 18.9 | element 4 |
| 8 | -38.98 | 0.42 | air |  |
| 9 | -18.455 | 0.79 | 1.883 / 40.76 | element 5 |
| 10 | 30.191 | d10 | air |  |
| 11 | infinity | 0.14 | air |  |
| 12 | 4.989 | 2.2 | 1.497 / 81.54 | element 6, asphere |
| 13 | -14.752 | 0.1 | air | asphere |
| 14 | infinity | 0 | air |  |
| 15 | 6.955 | 1.95 | 1.51633 / 64.14 | element 7 |
| 16 | 28.287 | 0.69 | 1.6668 / 33.05 | element 8 |
| 17 | 3.379 | d17 | air |  |
| 18 | 36.911 | 1.96 | 1.6935 / 53.21 | element 9, asphere |
| 19 | -20.395 | d19 | air |  |
| 20 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 3.30421E-05 | -3.16331E-08 | -3.25E-10 | 2.39929E-12 |
| 5 | 0 | 5.35538E-05 | 4.60091E-06 | -1.48875E-08 | -4.13261E-10 |
| 6 | 0 | -2.58349E-04 | 6.96644E-06 | -4.05237E-08 | 3.3209E-09 |
| 12 | 0 | -7.90545E-04 | -1.03563E-05 | -1.56201E-06 | 1.92987E-07 |
| 13 | 0 | 5.96245E-04 | 3.7274E-06 | -1.23081E-06 | 2.60366E-07 |
| 18 | 0 | 1.26076E-04 | 1.48024E-05 | -6.90546E-07 | 1.20624E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.716 | mm | 0.0269 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 16.93 | mm | 0.0677 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.843 | mm | 0.0274 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 44.43 | mm | 0.178 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.614 | mm | 0.0222 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 6.76029),
  `bf_2` (calculated 6.88303). The patent means something else, or the number was misread.
- **Doubtful: d19 at position 2.** The patent prints 5.33. With 5.42 the image falls at the printed
  distance, as at the other positions. With 5.33 it lies 0.09 mm behind.
