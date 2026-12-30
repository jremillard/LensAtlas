# Zoom lens, 4 elements, 39 to 112.42 mm, f/3.57 to 10.29

- lens: US5900990A/example-1
- source: US5900990A
- example: Table 1 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 112.42
- f_number: 3.57 to 10.29
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of only four single lenses for compact cameras by Minolta, from the patent "Zoom lens
system". It has a positive front group and a negative rear group, which come closer to each other
for the long focal lengths.. One lens is made of plastic.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d9 |
|---|---|---|---|---|
| 1 | 39 | 3.57 | 16.846 | 7.194736 |
| 2 | 66.28 | 6.07 | 7.997 | 31.38831 |
| 3 | 112.42 | 10.29 | 2.804 | 72.31933 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.693 | 2.549 | 1.84506 / 23.66 | element 1, asphere |
| 2 | 19.745 | 4.716 | air | asphere |
| 3 | 86.109 | 4.971 | 1.51823 / 58.96 | element 2 |
| 4 | -13.62 | 1.784 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -58.665 | 3.441 | 1.5251 / 56.38 | element 3, asphere |
| 7 | -29.248 | 5.098 | air | asphere |
| 8 | -12.108 | 1.147 | 1.713 / 53.93 | element 4 |
| 9 | -63.788 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -1.3881818E-04 | 0 | -6.6851676E-07 | 0 | 3.9837139E-10 | 0 | 3.790926E-11 | 0 | -7.1984486E-13 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | -9.4535488E-05 | 0 | -7.7143702E-07 | 0 | 1.8131231E-08 | 0 | -1.1276815E-10 | 0 | -6.7650271E-13 | 0 | 0 | 0 | 0 |
| 6 | 0 | -1.3778319E-04 | 1.452362E-04 | -3.1110873E-05 | 3.6083467E-06 | 8.3483415E-08 | -2.2804377E-08 | -1.7808179E-09 | 1.8075323E-10 | 1.0012814E-11 | -9.2094139E-13 | 1.5342468E-16 | 2.5197592E-16 | 3.8656385E-17 | 4.338438E-18 |
| 7 | 0 | -1.3968546E-04 | 5.9071111E-05 | -8.394953E-06 | -1.434269E-07 | 6.2816253E-08 | 2.6098631E-08 | -4.168004E-09 | 8.266612E-11 | 9.8006969E-12 | -8.6700682E-13 | 4.2720625E-14 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 66.28 | mm | 0.265 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 112.42 | mm | 0.45 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms go up to the 16th power and some of them are odd: z has terms in r^3, r^5 and
  so on.
- The table was read by an AI from the text of the patent and traced before it was taken.
