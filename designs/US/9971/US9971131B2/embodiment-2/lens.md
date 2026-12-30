# Zoom lens, 12 elements, 4.49 to 167.49 mm, f/3.25 to 7.1

- lens: US9971131B2/embodiment-2
- source: US9971131B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 4.49 to 167.49
- f_number: 3.25 to 7.1
- half_field_deg: 36.26 to 1.33
- wavelength_um: 0.4358
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus having the
same". It has 12 elements and 6 aspheric surfaces. The focal length is 4.49 to 167.49 mm at f/3.25
to 7.1, with a half field of 36.26 to 1.33 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.49 | 3.25 | 36.26 | 0.29 | 26.82 | 2.62 | 2.61 | 6.55 |
| 2 | 14 | 4.43 | 15.47 | 11.39 | 10.39 | 3.07 | 3.43 | 15.41 |
| 3 | 167.49 | 7.1 | 1.33 | 33.62 | 0.56 | 6.74 | 21.11 | 2.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.074 | 0.9 | 1.91082 / 35.3 | element 1 |
| 2 | 26.329 | 4 | 1.497 / 81.6 | element 2 |
| 3 | -66737.393 | 0.05 | air |  |
| 4 | 26.869 | 3.25 | 1.59282 / 68.6 | element 3 |
| 5 | 182.166 | d5 | air |  |
| 6 | 104.351 | 0.4 | 1.83481 / 42.7 | element 4 |
| 7 | 6.031 | 3.62 | air |  |
| 8 | -17.501 | 0.35 | 1.83481 / 42.7 | element 5 |
| 9 | 30.358 | 0.05 | air |  |
| 10 | 14.338 | 1.6 | 1.95906 / 17.5 | element 6 |
| 11 | 149.764 | d11 | air |  |
| 12 | 7.165 | 1.94 | 1.4971 / 81.6 | element 7, asphere |
| 13 | 230.856 | 1.65 | air | asphere |
| 14 | infinity | 0.65 | air |  |
| 15 | 7.772 | 0.4 | 2.00069 / 25.5 | element 8 |
| 16 | 5.903 | 0.6 | air |  |
| 17 | 11.002 | 1.83 | 1.4971 / 81.6 | element 9, asphere |
| 18 | -33.857 | 0 | air | asphere |
| 19 | infinity | d19 | air |  |
| 20 | -14.637 | 0.5 | 1.55624 / 51 | element 10, asphere |
| 21 | 20.021 | d21 | air |  |
| 22 | 16.622 | 4.2 | 1.502 / 58 | element 11, asphere |
| 23 | -9.758 | 0.2 | air |  |
| 24 | -8.871 | 0.5 | 1.61 / 28 | element 12 |
| 25 | -13.189 | d25 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -0.716273 | -1.53471E-04 | 1.74966E-05 | 4.69757E-07 |
| 13 | -15241.7 | -2.33725E-04 | 3.56175E-05 | 0 |
| 17 | -12.4423 | 8.67991E-04 | 3.17416E-05 | 0 |
| 18 | -77.6547 | -2.02924E-04 | 4.85483E-05 | 0 |
| 20 | -0.523051 | -7.19566E-05 | 6.91265E-06 | 0 |
| 22 | 4.33555 | -1.12432E-04 | -2.24135E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.49 | mm | 0.018 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.21 | mm | 0.0328 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 17.07 | mm | 0.0683 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 167.49 | mm | 0.67 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.22 | mm | 0.0837 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
