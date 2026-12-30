# Zoom lens, 12 elements, 5.07 to 18 mm, f/3.53 to 5.21

- lens: US8270090B2/example-3
- source: US8270090B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 18
- f_number: 3.53 to 5.21
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 12 elements and 6 aspheric surfaces. The focal length is 5.07 to 18 mm at f/3.53
to 5.21. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.53 | not given | 0.5 | 11.26 | 5.47 | 1.51 |
| 2 | 9.4 | 4.66 | not given | 6.77 | 4.99 | 3.96 | 3.02 |
| 3 | 18 | 5.21 | not given | 11.26 | 0.5 | 2.05 | 4.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.023 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 9.552 | 2.17 | air |  |
| 3 | infinity | 8.2 | 1.92286 / 18.9 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 16.345 | 2.76 | 1.76802 / 49.24 | element 2, asphere |
| 6 | -20.808 | 0.5 | 1.80486 / 24.74 | element 3, asphere |
| 7 | -20.448 | d7 | air | asphere |
| 8 | 102.127 | 0.5 | 1.883 / 40.76 | element 4 |
| 9 | 7.539 | 1.29 | air |  |
| 10 | -17.549 | 0.45 | 1.883 / 40.76 | element 5 |
| 11 | 9.328 | 1.04 | 1.92286 / 20.88 | element 6 |
| 12 | 12057.593 | d12 | air |  |
| 13 | 7.713 | 1.53 | 1.61881 / 63.85 | element 7, asphere |
| 14 | -1869.515 | 1 | air | asphere |
| 15 | infinity | d15 | air | stop |
| 16 | 7.54 | 2.31 | 1.59201 / 67.02 | element 8, asphere |
| 17 | -8.718 | 0.54 | 1.92286 / 20.88 | element 9 |
| 18 | -12.573 | d18 | air |  |
| 19 | -23.438 | 0.5 | 2.0033 / 28.27 | element 10 |
| 20 | 4.331 | 2.05 | 1.497 / 81.54 | element 11 |
| 21 | 10.416 | 0.89 | air |  |
| 22 | 13.89 | 1.8 | 1.84666 / 23.78 | element 12 |
| 23 | -965.211 | 4.15 | air |  |
| 24 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -8.29849E-05 | -1.93306E-06 | 5.63887E-08 | -1.39775E-09 |
| 6 | 0 | -8.73969E-05 | -1.70221E-06 | 0 | -1.12461E-09 |
| 7 | 0 | -4.13394E-05 | -1.68314E-06 | 4.71082E-08 | -1.12461E-09 |
| 13 | 0 | -1.08552E-04 | -3.35378E-05 | 7.17538E-06 | -2.36057E-07 |
| 14 | 0 | 1.75203E-04 | -4.32494E-05 | 1.01632E-05 | -3.8516E-07 |
| 16 | 0 | -5.74224E-04 | -3.74061E-05 | 5.26027E-06 | -2.88272E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.68 | mm | 0.0227 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 9.4 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.68 | mm | 0.0227 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.68 | mm | 0.0227 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
