# Zoom lens, 9 elements, 6.6 to 44.28 mm, f/3.3 to 5.23

- lens: US7755848B2/example-1
- source: US7755848B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.6 to 44.28
- f_number: 3.3 to 5.23
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 6.6 to
44.28 mm at f/3.3 to 5.23. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 6.6 | 3.3 | not given | 0.6 | 14.58 | 3.24 | 5.06 |
| 2 | 17 | 4.56 | not given | 7.21 | 8.31 | 9.96 | 4.45 |
| 3 | 44.28 | 5.23 | not given | 13.71 | 1.68 | 13.47 | 3.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 500.207 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 45.739 | 0.1 | air |  |
| 3 | 19.596 | 3.46 | 1.6935 / 53.21 | element 2 |
| 4 | -34.537 | d4 | air | asphere |
| 5 | -17.59 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 6 | 10.463 | 0.88 | air | asphere |
| 7 | 14.61 | 1.95 | 1.94595 / 17.98 | element 4 |
| 8 | -82.373 | 0.4 | air |  |
| 9 | -21.383 | 0.79 | 1.883 / 40.76 | element 5 |
| 10 | 28.821 | d10 | air |  |
| 11 | infinity | 0.1 | air |  |
| 12 | 5.254 | 2.45 | 1.59201 / 67.02 | element 6, asphere |
| 13 | -29.571 | 0.1 | air | asphere |
| 14 | infinity | 0 | air |  |
| 15 | 4.791 | 1.28 | 1.48749 / 70.23 | element 7 |
| 16 | 6.925 | 0.8 | 2.00069 / 25.46 | element 8 |
| 17 | 3.21 | d17 | air |  |
| 18 | 37.416 | 1.9 | 1.7433 / 49.33 | element 9, asphere |
| 19 | -22.377 | d19 | air |  |
| 20 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 3.91766E-05 | -1.77968E-08 | -6.65444E-10 | 4.31894E-12 |
| 5 | 0 | 8.38673E-05 | 5.42081E-06 | -7.08744E-08 | 1.98215E-10 |
| 6 | 0 | -2.01234E-04 | 7.58799E-06 | -1.78418E-08 | 1.68048E-09 |
| 12 | 0 | -3.98391E-04 | 6.4748E-07 | -1.71049E-06 | 2.44901E-07 |
| 13 | 0 | 7.22162E-04 | 1.82097E-05 | -3.19628E-06 | 4.88986E-07 |
| 18 | 0 | 1.56725E-04 | 9.81895E-06 | -3.64558E-07 | 5.59353E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.6 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.459 | mm | 0.0258 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.866 | mm | 0.0235 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 44.28 | mm | 0.177 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.594 | mm | 0.0221 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 6.49432),
  `bf_3` (calculated 4.53996). The patent means something else, or the number was misread.
