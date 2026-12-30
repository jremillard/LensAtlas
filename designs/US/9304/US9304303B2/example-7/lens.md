# Zoom lens, 14 elements, 4.11 to 155.74 mm, f/3.09 to 6.66

- lens: US9304303B2/example-7
- source: US9304303B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.11 to 155.74
- f_number: 3.09 to 6.66
- half_field_deg: 44.25 to 1.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zoom lens system, imaging optical device, and
digital apparatus". It has 14 elements and 7 aspheric surfaces. The focal length is 4.11 to 155.74
mm at f/3.09 to 6.66, with a half field of 44.25 to 1.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d19 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.11 | 3.09 | 44.25 | 0.6 | 28.378 | 5.941 | 3.744 | 2.518139 |
| 2 | 24.19 | 5.11 | 9.4 | 24.784 | 9.267 | 9.366 | 18.93 | 2.543407 |
| 3 | 155.74 | 6.66 | 1.45 | 43.639 | 0.659 | 14.168 | 31.379 | 2.625187 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.256 | 1.2 | 1.90366 / 31.32 | element 1 |
| 2 | 37.691 | 5.306 | 1.497 / 81.61 | element 2 |
| 3 | -242.539 | 0.1 | air |  |
| 4 | 35.114 | 4.012 | 1.62229 / 53.17 | element 3 |
| 5 | 190.221 | d5 | air |  |
| 6 | 92.871 | 0.6 | 1.90366 / 31.32 | element 4 |
| 7 | 8.873 | 4.65 | air |  |
| 8 | -12.152 | 0.5 | 1.83481 / 42.72 | element 5 |
| 9 | 14.3 | 1.903 | 1.94595 / 17.98 | element 6 |
| 10 | -32.698 | 0.8 | air |  |
| 11 | -24.217 | 0.8 | 1.58913 / 61.25 | element 7, asphere |
| 12 | -63.539 | d12 | air | asphere |
| 13 | infinity | 1 | air | stop |
| 14 | 9.219 | 3.483 | 1.7433 / 49.33 | element 8, asphere |
| 15 | -18.083 | 3.46 | 1.834 / 37.34 | element 9 |
| 16 | 6.636 | 2.601 | 1.618 / 63.39 | element 10 |
| 17 | 158.809 | 0.715 | air |  |
| 18 | 26.255 | 1.283 | 1.53048 / 55.72 | element 11, asphere |
| 19 | 71.828 | d19 | air | asphere |
| 20 | 14.369 | 2.455 | 1.57098 / 50.8 | element 12 |
| 21 | -40.101 | 1 | 1.90366 / 31.32 | element 13 |
| 22 | 52.671 | d22 | air |  |
| 23 | 36.052 | 1.8 | 1.53048 / 55.72 | element 14, asphere |
| 24 | 599.956 | 0.8 | air | asphere |
| 25 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | 0 | 2.111713E-04 | -1.2138508E-05 | 1.0470648E-07 | 2.8570893E-10 | 0 | 0 |
| 12 | 0 | 1.6829279E-04 | -1.085718E-05 | 1.4238292E-07 | -6.3875237E-10 | 0 | 0 |
| 14 | 0.0192 | -5.189877E-05 | 1.0802812E-06 | -1.1611541E-07 | 7.2486478E-09 | -2.0244033E-10 | 1.8879901E-12 |
| 18 | 0 | -1.6727629E-04 | -1.5124851E-05 | -3.9430676E-07 | -8.3296333E-10 | 0 | 0 |
| 19 | 0 | 1.13433E-04 | -1.0863046E-05 | -4.4368767E-07 | 8.9945171E-09 | 0 | 0 |
| 23 | 0 | -1.7269178E-03 | 1.3678435E-04 | -8.0552161E-06 | 1.5082436E-07 | 0 | 0 |
| 24 | 0 | -2.1618556E-03 | 1.8380507E-04 | -1.0148114E-05 | 1.868104E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.11 | mm | 0.0164 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.52 | mm | 0.0101 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 24.19 | mm | 0.0968 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.55 | mm | 0.0121 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 155.74 | mm | 0.623 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.62 | mm | 0.0779 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
