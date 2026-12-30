# Zoom lens, 6 elements, 6.27 to 18.26 mm, f/3.39 to 5.9

- lens: US7339745B2/example-4
- source: US7339745B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.27 to 18.26
- f_number: 3.39 to 5.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 6 elements and 3 aspheric surfaces. The focal length is 6.27 to
18.26 mm at f/3.39 to 5.9. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 6.27 | 3.39 | not given | 12.37 | 2.75 | 3.59 |
| 2 | 10.7 | 4.34 | not given | 5.07 | 2.64 | 6.53 |
| 3 | 18.26 | 5.9 | not given | 0.63 | 2.71 | 11.08 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.218 | 1 | 1.883 / 40.76 | element 1 |
| 2 | 5.195 | 1.6 | air | asphere |
| 3 | 7.658 | 1.57 | 1.83297 / 23.93 | element 2 |
| 4 | 16.048 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 3.663 | 2.05 | 1.68754 / 49.9 | element 3, asphere |
| 7 | -31.727 | 0.5 | 1.77797 / 28.17 | element 4 |
| 8 | 3.415 | 0.41 | air |  |
| 9 | 6.275 | 1.49 | 1.73261 / 43.71 | element 5 |
| 10 | -13.793 | d10 | air |  |
| 11 | -8.238 | 1 | 1.66701 / 51.5 | element 6, asphere |
| 12 | -51.089 | d12 | air |  |
| 13 | infinity | 0.84 | 1.53996 / 59.45 |  |
| 14 | infinity | 0.26 | air |  |
| 15 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.08658E-04 | -1.76184E-05 | 4.9315E-07 | -4.70815E-08 |
| 6 | -0.273 | -4.17703E-04 | 1.73031E-05 | -4.52094E-06 | 2.69291E-07 |
| 11 | 0 | -1.01531E-03 | -1.81385E-04 | 1.37151E-05 | 1.33887E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.27 | mm | 0.0251 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 10.7 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 18.26 | mm | 0.073 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
