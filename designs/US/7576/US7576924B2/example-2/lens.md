# Zoom lens, 6 elements, 5.8 to 22.2 mm, f/2.71 to 6

- lens: US7576924B2/example-2
- source: US7576924B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 22.2
- f_number: 2.71 to 6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Two-unit zoom lens system and image pickup
apparatus using the same". It has 6 elements and 3 aspheric surfaces. The focal length is 5.8 to
22.2 mm at f/2.71 to 6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 |
|---|---|---|---|---|---|
| 1 | 5.8 | 2.71 | not given | 12.17 | 1.3 |
| 2 | 11.5 | 3.85 | not given | 4.33 | 5.48 |
| 3 | 22.2 | 6 | not given | 0.49 | 13.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.483 | 0.7 | 1.883 / 40.76 | element 1 |
| 2 | 6.256 | 1.46 | air | asphere |
| 3 | 12.278 | 1.52 | 1.84666 / 23.78 | element 2 |
| 4 | -353.569 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 5.791 | 2.4 | 1.61772 / 49.81 | element 3, asphere |
| 7 | -10.057 | 0.5 | 2.00069 / 25.46 | element 4 |
| 8 | 29.274 | 0.25 | air |  |
| 9 | 8.54 | 2.15 | 1.51742 / 52.43 | element 5 |
| 10 | -12.235 | 5.99 | air | asphere |
| 11 | -3.567 | 1 | 1.618 / 63.33 | element 6 |
| 12 | -6.673 | d12 | air |  |
| 13 | infinity | 0.84 | 1.53996 / 59.45 |  |
| 14 | infinity | 0.26 | air |  |
| 15 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -6.81162E-04 | 2.01536E-05 | -2.08991E-06 | 4.58655E-08 |
| 6 | -0.456 | -1.96453E-05 | 1.9611E-05 | 2.34309E-07 | 0 |
| 10 | 0 | 1.06482E-03 | 3.13255E-05 | -2.41829E-06 | 2.00493E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.18 | mm | 0.0287 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 22.2 | mm | 0.0888 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 15.02 | mm | 0.0601 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
