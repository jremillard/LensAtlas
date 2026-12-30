# Zoom lens, 12 elements, 4.38 to 188.09 mm, f/3.58 to 6.28

- lens: US9971131B2/embodiment-4
- source: US9971131B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 4.38 to 188.09
- f_number: 3.58 to 6.28
- half_field_deg: 35.98 to 1.18
- wavelength_um: 0.4358
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus having the
same". It has 12 elements and 5 aspheric surfaces. The focal length is 4.38 to 188.09 mm at f/3.58
to 6.28, with a half field of 35.98 to 1.18 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.38 | 3.58 | 35.98 | 0.65 | 29.76 | 10.89 | 4 | 4.64 | 4.67 |
| 2 | 10.93 | 4.13 | 19.51 | 14.54 | 6.71 | 11.26 | 4.5 | 4.29 | 12.04 |
| 3 | 188.09 | 6.28 | 1.18 | 59.59 | 1.05 | 0.35 | 10.42 | 17.4 | 5.02 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.857 | 1.2 | 1.834 / 37.2 | element 1 |
| 2 | 43.839 | 4.7 | 1.497 / 81.5 | element 2 |
| 3 | -153.423 | 0.05 | air |  |
| 4 | 36.322 | 3.05 | 1.48749 / 70.2 | element 3 |
| 5 | 111.139 | d5 | air |  |
| 6 | 422.344 | 0.6 | 1.83481 / 42.7 | element 4 |
| 7 | 7.799 | 4.4 | air |  |
| 8 | -20.25 | 0.5 | 1.804 / 46.6 | element 5 |
| 9 | 49.961 | 0.05 | air |  |
| 10 | 19.47 | 1.93 | 1.94595 / 18 | element 6 |
| 11 | 568.694 | d11 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | 8.521 | 2.75 | 1.4971 / 81.6 | element 7, asphere |
| 14 | -40.517 | 2.57 | air | asphere |
| 15 | 25.688 | 0.4 | 1.83481 / 42.7 | element 8 |
| 16 | 9.017 | 0.6 | air |  |
| 17 | 15.243 | 2.8 | 1.4971 / 81.6 | element 9, asphere |
| 18 | -23.049 | 0.5 | air | asphere |
| 19 | infinity | d19 | air |  |
| 20 | -24.911 | 0.4 | 1.60737 / 27 | element 10 |
| 21 | 26.95 | 0.2 | air |  |
| 22 | 31.107 | 0.8 | 1.5316 / 55.8 | element 11 |
| 23 | 114.671 | d23 | air |  |
| 24 | 17.895 | 2.9 | 1.5316 / 55.8 | element 12, asphere |
| 25 | -43.6 | d25 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.278153 | 1.65829E-05 | -2.48705E-06 | -1.05222E-07 |
| 14 | 0 | 2.74395E-04 | -1.01879E-05 | 0 |
| 17 | 0 | 1.44799E-04 | -1.52215E-05 | 0 |
| 18 | 0 | 8.40564E-05 | -5.58969E-06 | 0 |
| 24 | 0 | -1.78822E-05 | 1.53993E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.38 | mm | 0.0175 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.33 | mm | 0.0253 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 10.93 | mm | 0.0437 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.7 | mm | 0.0548 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 188.09 | mm | 0.752 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.68 | mm | 0.094 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
