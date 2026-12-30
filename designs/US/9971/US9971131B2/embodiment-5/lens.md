# Zoom lens, 13 elements, 4.43 to 200 mm, f/2.98 to 6.08

- lens: US9971131B2/embodiment-5
- source: US9971131B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 200
- f_number: 2.98 to 6.08
- half_field_deg: 36.61 to 1.11
- wavelength_um: 0.4358
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus having the
same". It has 13 elements and 5 aspheric surfaces. The focal length is 4.43 to 200 mm at f/2.98 to
6.08, with a half field of 36.61 to 1.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.025 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 2.98 | 36.61 | 0.65 | 29.76 | 10.31 | 4.1 | 0.91 | 4.83 | 3.06 |
| 2 | 11.15 | 3.6 | 19.17 | 13.86 | 7.33 | 10.38 | 3.98 | 0.99 | 4.74 | 11.37 |
| 3 | 200 | 6.08 | 1.11 | 57.78 | 1.05 | 0.35 | 9.1 | 3.94 | 19.26 | 2.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.904 | 1.2 | 1.834 / 37.2 | element 1 |
| 2 | 43.685 | 5.2 | 1.497 / 81.5 | element 2 |
| 3 | -148.399 | 0.05 | air |  |
| 4 | 36.292 | 3.4 | 1.48749 / 70.2 | element 3 |
| 5 | 112.594 | d5 | air |  |
| 6 | 305.621 | 0.6 | 1.83481 / 42.7 | element 4 |
| 7 | 7.797 | 4.4 | air |  |
| 8 | -19.977 | 0.5 | 1.804 / 46.6 | element 5 |
| 9 | 49.748 | 0.05 | air |  |
| 10 | 19.389 | 1.93 | 1.94595 / 18 | element 6 |
| 11 | 329.425 | d11 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | 8.821 | 2.75 | 1.4971 / 81.6 | element 7, asphere |
| 14 | -34.109 | 2.57 | air | asphere |
| 15 | 25.932 | 0.4 | 1.8061 / 33.3 | element 8 |
| 16 | 9.215 | 0.6 | air |  |
| 17 | 15.419 | 2.8 | 1.4971 / 81.6 | element 9, asphere |
| 18 | -20.481 | 0 | air | asphere |
| 19 | infinity | d19 | air |  |
| 20 | -18.008 | 0.4 | 1.5348 / 55.7 | element 10 |
| 21 | 22.324 | d21 | air |  |
| 22 | 24.57 | 1 | 1.90366 / 31.3 | element 11 |
| 23 | 44.064 | d23 | air |  |
| 24 | 20.783 | 2.9 | 1.5316 / 55.8 | element 12, asphere |
| 25 | -13.545 | 0.3 | air |  |
| 26 | -13.276 | 0.5 | 1.6354 / 23.9 | element 13 |
| 27 | -31.868 | d27 | air |  |
| 28 | infinity | 1 | 1.51633 / 64.1 |  |
| 29 | infinity | 1 | air | to the image |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.278153 | -5.03877E-06 | -2.10411E-06 | -9.2274E-08 |
| 14 | 0 | 2.60464E-04 | -8.61164E-06 | 0 |
| 17 | 0 | 2.15241E-04 | -9.46935E-06 | 0 |
| 18 | 0 | 1.50934E-04 | -2.17869E-06 | 0 |
| 24 | 0 | -6.15845E-06 | 6.46551E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.72 | mm | 0.0189 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 11.15 | mm | 0.0446 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.02 | mm | 0.0521 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 200 | mm | 0.8 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.82 | mm | 0.1 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
