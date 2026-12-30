# Zoom lens, 12 elements, 5 to 49 mm, f/4.31 to 7.21

- lens: US8599491B2/example-4
- source: US8599491B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 49
- f_number: 4.31 to 7.21
- half_field_deg: 42.12 to 4.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and electronic imaging apparatus
incorporating the same". It has 12 elements and 7 aspheric surfaces. The focal length is 5 to 49 mm
at f/4.31 to 7.21, with a half field of 42.12 to 4.39 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 4.31 | 42.12 | 0.34 | 9.12 | 8.32 | 1.77 | 6.94 |
| 2 | 15.65 | 5.57 | 13.53 | 5.54 | 3.92 | 3.85 | 8.76 | 4.45 |
| 3 | 49 | 7.21 | 4.39 | 9.16 | 0.3 | 0.47 | 9.67 | 6.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | 1.82115 / 24.06 | element 1 |
| 2 | 16.412 | 1.9 | air | asphere |
| 3 | infinity | 8.4 | 1.883 / 40.76 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 44.886 | 1.9 | 1.497 / 81.61 | element 2 |
| 6 | -15.759 | 0.1 | air |  |
| 7 | 12.511 | 1.79 | 1.57967 / 60 | element 3 |
| 8 | -95.8 | d8 | air |  |
| 9 | -47.44 | 0.5 | 1.8061 / 40.92 | element 4 |
| 10 | 4.491 | 1.2 | air | asphere |
| 11 | -11.015 | 0.5 | 1.7725 / 49.6 | element 5 |
| 12 | 7.975 | 1.1 | 1.92286 / 18.9 | element 6 |
| 13 | -146.256 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 7.498 | 0.94 | 1.6935 / 53.21 | element 7, asphere |
| 16 | 18.054 | d16 | air |  |
| 17 | 5.066 | 1.9 | 1.497 / 81.61 | element 8, asphere |
| 18 | -21.38 | 1.5 | air | asphere |
| 19 | 20.244 | 1.14 | 1.5927 / 35.31 | element 9 |
| 20 | -8.488 | 0.5 | 1.82115 / 24.06 | element 10 |
| 21 | 9.236 | d21 | air | asphere |
| 22 | -15.848 | 0.5 | 1.8061 / 40.92 | element 11 |
| 23 | 215.413 | d23 | air |  |
| 24 | 27.931 | 2.47 | 1.51 / 60 | element 12 |
| 25 | -6.937 | 0.3 | air | asphere |
| 26 | infinity | 1.55 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 9.13348E-05 | 1.43222E-07 | -9.18067E-10 | 0 |
| 10 | 0 | -6.66705E-04 | -3.13125E-05 | -2.13641E-07 | 2.52527E-07 |
| 15 | -1.004 | 2.68471E-05 | 0 | 0 | 0 |
| 17 | 0 | -3.16813E-04 | -2.84537E-06 | 2.10723E-07 | 0 |
| 18 | 0 | 1.47368E-04 | 1.65817E-05 | 0 | 0 |
| 21 | 0 | 2.08213E-03 | 6.78512E-05 | 1.85266E-06 | 1.00078E-06 |
| 25 | 0 | 1.38985E-03 | -2.00951E-05 | 2.97973E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.69 | mm | 0.00676 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 15.65 | mm | 0.0626 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.66 | mm | 0.00783 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.61 | mm | 0.0245 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 1.72196),
  `bf_2` (calculated 1.70874), `bf_3` (calculated 1.70684). The printed values are the sum of the
  last printed spaces, that is, the place of the image plane; the paraxial focus lies a few
  hundredths of a millimetre behind it, as usual for a best-focus image plane.
