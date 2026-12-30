# Zoom lens, 4 elements, 36.05 to 102.8 mm, f/4.6 to 9.4

- lens: US5900990A/example-6
- source: US5900990A
- example: Table 6 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.05 to 102.8
- f_number: 4.6 to 9.4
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
- Stop: not given in the table. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 |
|---|---|---|---|---|
| 1 | 36.05 | 4.6 | 18.495 | 5.647334 |
| 2 | 60.9 | 6.6 | 9.559 | 28.32521 |
| 3 | 102.8 | 9.4 | 4.275 | 66.55934 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.316 | 2.5 | 1.84506 / 23.66 | element 1, asphere |
| 2 | 18.179 | 4.4 | air | asphere |
| 3 | 70.772 | 4.9 | 1.51823 / 58.96 | element 2 |
| 4 | -13.396 | d4 | air |  |
| 5 | -36.674 | 3.3 | 1.5251 / 56.38 | element 3, asphere |
| 6 | -22.729 | 4.88 | air | asphere |
| 7 | -11.301 | 1 | 1.713 / 53.93 | element 4 |
| 8 | -47.101 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -1.5858204E-04 | 0 | -8.1657214E-07 | 0 | 3.7509731E-09 | 0 | 4.5036176E-11 | 0 | -1.8753427E-12 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | -1.2162416E-04 | 0 | -7.2785983E-07 | 0 | 2.2702527E-08 | 0 | -1.949073E-10 | 0 | -1.030008E-12 | 0 | 3.0842552E-15 | 0 | 0 |
| 5 | 0 | -2.7877733E-04 | 1.9040225E-04 | -4.010125E-05 | 4.8439051E-06 | 9.4745787E-08 | -4.6109612E-08 | -7.2220467E-10 | 3.166118E-10 | 7.1756035E-12 | -1.7834296E-12 | 3.3841061E-16 | 5.936587E-16 | 9.7281019E-17 | 1.16619E-17 |
| 6 | 0 | -3.0124288E-04 | 1.0251088E-04 | -1.354264E-05 | -2.5884745E-07 | 4.3681722E-08 | 5.4232429E-08 | -7.9162069E-09 | 1.9583317E-11 | 3.4849603E-11 | -4.356407E-13 | -7.3742945E-14 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.05 | mm | 0.144 | printed | Table 6 in text.md |
| f_2 | focal length | position 2 | 60.9 | mm | 0.244 | printed | Table 6 in text.md |
| f_3 | focal length | position 3 | 102.8 | mm | 0.411 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms go up to the 16th power and some of them are odd: z has terms in r^3, r^5 and
  so on.
- The table was read by an AI from the text of the patent and traced before it was taken.
