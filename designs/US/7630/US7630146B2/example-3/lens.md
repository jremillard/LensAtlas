# Zoom lens, 7 elements, 6.8 to 19.6 mm, f/3.9 to 6

- lens: US7630146B2/example-3
- source: US7630146B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.8 to 19.6
- f_number: 3.9 to 6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Two-unit zoom lens and image pickup apparatus
equipped with same". It has 7 elements and 5 aspheric surfaces. The focal length is 6.8 to 19.6 mm
at f/3.9 to 6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 4 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d12 |
|---|---|---|---|---|---|
| 1 | 6.8 | 3.9 | not given | 19.25 | 1.8 |
| 2 | 13.74 | 5.04 | not given | 5.97 | 5.82 |
| 3 | 19.6 | 6 | not given | 2.08 | 9.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.815 | 0.5 | 1.497 / 81.54 | element 1, asphere |
| 2 | 10.941 | 1.15 | 1.84666 / 23.78 | element 2 |
| 3 | 13.902 | d3 | air | asphere |
| 4 | infinity | -0.04 | air | stop |
| 5 | 4.551 | 1.83 | 1.72916 / 54.68 | element 3, asphere |
| 6 | 8.057 | 1.2 | 1.497 / 81.54 | element 4 |
| 7 | 5.646 | 0.5 | air | asphere |
| 8 | 7.883 | 1.75 | 1.72916 / 54.68 | element 5 |
| 9 | 1190.884 | 1.35 | 1.94595 / 17.98 | element 6 |
| 10 | 8.753 | 4.29 | air | asphere |
| 11 | 8 | 2.63 | 1.7552 / 27.51 | element 7 |
| 12 | 13.916 | d12 | air |  |
| 13 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.93453E-04 | -2.64599E-06 | -2.24119E-08 | 2.97856E-10 |
| 3 | 0 | 1.13735E-04 | 4.24332E-06 | -2.79169E-07 | 2.92069E-09 |
| 5 | 0 | 9.14199E-05 | -1.31362E-04 | 3.90582E-05 | -4.1467E-06 |
| 7 | 0 | 2.88368E-03 | -4.44459E-04 | 1.92375E-04 | -2.13182E-05 |
| 10 | 0 | 1.06607E-03 | 3.48197E-05 | 6.44665E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.8 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.28 | mm | 0.0131 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 13.74 | mm | 0.055 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.31 | mm | 0.0292 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 19.6 | mm | 0.0784 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.7 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 3.29368). The
  patent means something else, or the number was misread.
