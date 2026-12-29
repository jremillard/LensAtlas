# Zoom lens, 7 elements, 29.04 to 53.94 mm, f/4.63 to 7.8

- lens: US5864435A/example-5
- source: US5864435A
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29.04 to 53.94
- f_number: 4.63 to 7.8
- half_field_deg: 36.4 to 22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co. Ltd. from the patent "Compact wide-angle zoom lens". It has 7
elements and 4 aspheric surfaces. The focal length is 29.04 to 53.94 mm at f/4.63 to 7.8, with a
half field of 36.4 to 22 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 29.04 | 4.63 | 36.4 | 7.29 | 9.842243 |
| 2 | 53.94 | 7.8 | 22 | 2.94 | 32.953613 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.76 | 1.42 | 1.73077 / 40.5 | element 1, asphere |
| 2 | 479.505 | 1.5 | air | asphere |
| 3 | 44.189 | 1.1 | 1.66998 / 39.28 | element 2 |
| 4 | 19.74 | 2.51 | 1.48749 / 70.4 | element 3 |
| 5 | -31.313 | 0.13 | air |  |
| 6 | 49.995 | 3.02 | 1.48749 / 70.4 | element 4 |
| 7 | -9.455 | 0.6 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -47.778 | 1.8 | 1.4902 / 57.49 | element 5, asphere |
| 10 | -122.278 | 0.4 | air | asphere |
| 11 | -119.69 | 1.85 | 1.71736 / 29.5 | element 6 |
| 12 | -35.548 | 3.33 | air |  |
| 13 | -7.468 | 1.31 | 1.80235 / 46.7 | element 7 |
| 14 | -23.811 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.57399398 | 1.162471E-04 | 2.126008E-06 | -5.925495E-08 | -8.3258276E-10 |
| 2 | 0.001012 | 4.3120367E-04 | 5.0791643E-06 | 8.0363946E-08 | -1.9229663E-09 |
| 9 | -0.1092618 | 2.0231963E-04 | 2.9339466E-06 | -2.2676329E-08 | 7.3768857E-10 |
| 10 | 0.000653 | 3.4988155E-05 | 5.3467995E-07 | -5.4252425E-09 | 1.8383392E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.04 | mm | 0.116 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 53.94 | mm | 0.216 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints the angles the other way round, the smaller one for the short focal
  length. That is a misprint, and they are exchanged here.
