# Zoom lens, 13 elements, 4.41 to 188.7 mm, f/2.88 to 6.08

- lens: US9971131B2/embodiment-3
- source: US9971131B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 4.41 to 188.7
- f_number: 2.88 to 6.08
- half_field_deg: 36.77 to 1.18
- wavelength_um: 0.4358
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus having the
same". It has 13 elements and 4 aspheric surfaces. The focal length is 4.41 to 188.7 mm at f/2.88 to
6.08, with a half field of 36.77 to 1.18 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.41 | 2.88 | 36.77 | 0.65 | 29.76 | 10.62 | 3 | 3.83 | 6.04 |
| 2 | 11.82 | 3.64 | 18.16 | 14.21 | 5.71 | 11.22 | 4.51 | 4.72 | 12.02 |
| 3 | 188.7 | 6.08 | 1.18 | 58.67 | 0.69 | 0.71 | 10.26 | 20.37 | 1.78 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.105 | 1.2 | 1.834 / 37.2 | element 1 |
| 2 | 43.926 | 4.8 | 1.497 / 81.5 | element 2 |
| 3 | -155.81 | 0.05 | air |  |
| 4 | 36.264 | 3.2 | 1.48749 / 70.2 | element 3 |
| 5 | 110.572 | d5 | air |  |
| 6 | 210.583 | 0.6 | 1.83481 / 42.7 | element 4 |
| 7 | 7.859 | 4.4 | air |  |
| 8 | -20.576 | 0.5 | 1.804 / 46.6 | element 5 |
| 9 | 56.048 | 0.05 | air |  |
| 10 | 19.337 | 1.93 | 1.94595 / 18 | element 6 |
| 11 | 351.895 | d11 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | 8.865 | 2.75 | 1.4971 / 81.6 | element 7, asphere |
| 14 | -39.282 | 2.57 | air | asphere |
| 15 | 25.521 | 0.4 | 1.8061 / 33.3 | element 8 |
| 16 | 9.249 | 0.8 | air |  |
| 17 | 16.149 | 2.8 | 1.4971 / 81.6 | element 9, asphere |
| 18 | -20.284 | 0 | air | asphere |
| 19 | infinity | d19 | air |  |
| 20 | -31.957 | 0.4 | 1.502 / 58 | element 10 |
| 21 | 22.373 | d21 | air |  |
| 22 | 18.688 | 2.2 | 1.5316 / 55.8 | element 11 |
| 23 | -42.69 | 0.3 | air |  |
| 24 | -30.447 | 0.5 | 1.60737 / 27 | element 12 |
| 25 | 3846.825 | 0.2 | air |  |
| 26 | 98.915 | 1.2 | 1.48749 / 70.2 | element 13 |
| 27 | -32.207 | d27 | air |  |
| 28 | infinity | 1 | 1.51633 / 64.1 |  |
| 29 | infinity | 1 | air | to the image |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.278153 | 3.58043E-06 | -5.74597E-07 | -9.47184E-08 |
| 14 | 0 | 2.1854E-04 | -6.62032E-06 | 0 |
| 17 | 0 | 3.24109E-05 | -1.82397E-05 | 0 |
| 18 | 0 | 2.68288E-05 | -1.08004E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.41 | mm | 0.0176 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.7 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 11.82 | mm | 0.0473 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.67 | mm | 0.0547 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 188.7 | mm | 0.755 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.44 | mm | 0.0943 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
