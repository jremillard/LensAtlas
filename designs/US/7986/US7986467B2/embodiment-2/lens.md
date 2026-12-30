# Zoom lens, 6 elements, 4.01 to 11.43 mm, f/2.86 to 5.69

- lens: US7986467B2/embodiment-2
- source: US7986467B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.01 to 11.43
- f_number: 2.86 to 5.69
- half_field_deg: 30.7 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 7 aspheric surfaces. The focal length is 4.01 to 11.43 mm at f/2.86 to 5.69, with a half field
of 30.7 to 10.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d6 | d10 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 4.01 | 2.86 | 30.7 | 1.2 | 7.4 | 2.6 | 1.63 |
| 2 | 6.76 | 3.97 | 17.9 | 2.65 | 3.19 | 5.67 | 1.32 |
| 3 | 11.43 | 5.69 | 10.9 | 1.2 | 0.5 | 10.03 | 1.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.936 | 5.7 | 1.834 / 37.3 | element 1, asphere |
| 2 | infinity | 0.2 | air |  |
| 3 | 24.198 | 1.25 | 1.583 / 30 | element 2 |
| 4 | -10.741 | d4 | air | asphere |
| 5 | -7.53 | 0.5 | 1.53 / 55.8 | element 3, asphere |
| 6 | -92.513 | d6 | air |  |
| 7 | 3.452 | 1.6 | 1.743 / 49.3 | element 4, asphere |
| 8 | -6.674 | 0.38 | air | asphere |
| 9 | 97.096 | 1.4 | 1.821 / 24.1 | element 5 |
| 10 | 2.247 | d10 | air | asphere |
| 11 | -17.293 | 1.64 | 1.53 / 55.8 | element 6 |
| 12 | -3.147 | d12 | air | asphere |
| 13 | infinity | 0.5 | 1.517 / 64.2 |  |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.682E-04 | 3.877E-05 | -2.59E-06 | 7.857E-08 |
| 4 | 0 | 5.137E-04 | -8.325E-06 | 5.725E-06 | -2.963E-07 |
| 5 | 0 | 5.465E-04 | -4.948E-05 | 1.7E-05 | -1.474E-06 |
| 7 | 0 | -2.209E-03 | -8.327E-05 | -4.006E-05 | -4.903E-06 |
| 8 | 0 | 6.77E-03 | -8.545E-04 | 1.082E-05 | 0 |
| 10 | 0 | -5.877E-03 | 7.52E-04 | 1.198E-03 | -4.978E-04 |
| 12 | 0 | 8.163E-03 | 4.527E-04 | -1.015E-04 | 1.039E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.01 | mm | 0.016 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 6.76 | mm | 0.027 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 11.43 | mm | 0.0457 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 11.3782). The
  patent means something else, or the number was misread.
- Stop: the text says that the mount on the object side of the single positive lens of the third
  group (surface 7) is the stop.
