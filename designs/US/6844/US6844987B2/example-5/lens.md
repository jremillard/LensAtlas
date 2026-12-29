# Zoom lens, 6 elements, 24.7 to 48.5 mm, f/5.6 to 7.8

- lens: US6844987B2/example-5
- source: US6844987B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 48.5
- f_number: 5.6 to 7.8
- half_field_deg: 41.2 to 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens system for covering
superwide-angle area". It has 6 elements and 4 aspheric surfaces. The focal length is 24.7 to 48.5
mm at f/5.6 to 7.8, with a half field of 41.2 to 24.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 24.7 | 5.6 | 41.2 | 6.82 | 7.060113 |
| 2 | 34.8 | 6 | 31.87 | 3.25 | 17.197331 |
| 3 | 48.5 | 7.8 | 24.3 | 0.77 | 31.024566 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.5 | 0.9 | 1.72825 / 28.3 | element 1 |
| 2 | 11.881 | 0.15 | air |  |
| 3 | 10.542 | 3 | 1.68893 / 31.1 | element 2, asphere |
| 4 | -18.905 | 3.3 | air | asphere |
| 5 | -109.929 | 1 | 1.84666 / 23.8 | element 3 |
| 6 | 16.542 | 3.6 | 1.72342 / 38 | element 4 |
| 7 | -12.047 | d7 | air |  |
| 8 | -41.45 | 3.1 | 1.5247 / 56.2 | element 5, asphere |
| 9 | -19.684 | 4.15 | air | asphere |
| 10 | -8.659 | 1.3 | 1.7725 / 49.6 | element 6 |
| 11 | -55.009 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -1.477818 | -3.3103E-05 | 9.3071E-06 | -9.1547E-07 | 3.9229E-08 | -4.8666E-10 |
| 4 | -0.491252 | 1.25269E-04 | -6.3097E-07 | 5.2818E-07 | -4.2155E-08 | 1.1679E-09 |
| 8 | 0.3154 | 3.3773E-05 | 9.4927E-07 | -2.3984E-08 | 5.5171E-10 | -3.7568E-12 |
| 9 | -0.499701 | -8.1085E-05 | 6.3584E-07 | -4.657E-08 | 7.5274E-10 | -6.5558E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.06 | mm | 0.0282 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 34.8 | mm | 0.139 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.2 | mm | 0.0688 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 30.99 | mm | 0.124 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
