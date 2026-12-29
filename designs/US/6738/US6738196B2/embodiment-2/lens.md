# Projection lens, 15 elements, 1 mm

- lens: US6738196B2/embodiment-2
- source: US6738196B2
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens with distortion
correction and projection optical apparatus using it". It has 15 elements and 2 aspheric surfaces.
The focal length is 1 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d16 | d18 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.4911 | 0.6199 | 0.2453 | 0.1994 | 0.504184 |
| 2 | not given | not given | not given | 0.3819 | 0.503 | 0.444 | 0.2269 | 0.50414 |
| 3 | not given | not given | not given | 0.2917 | 0.4535 | 0.6359 | 0.1747 | 0.504059 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.617 | 0.0845 | 1.80519 / 25.4 | element 1 |
| 2 | 1.0123 | 0.1228 | air |  |
| 3 | 1.5991 | 0.0708 | 1.51823 / 58.9 | element 2 |
| 4 | 0.9573 | 0.0041 | 1.52771 / 41.8 | element 3 |
| 5 | 0.8779 | 0.4098 | air | asphere |
| 6 | -1.7885 | 0.0627 | 1.497 / 81.5 | element 4 |
| 7 | 2.6608 | d7 | air |  |
| 8 | 6.4085 | 0.2187 | 1.83481 / 42.7 | element 5 |
| 9 | -2.8072 | 0.0207 | air |  |
| 10 | 1.698 | 0.0654 | 1.51742 / 52.4 | element 6 |
| 11 | 1.8806 | 0.2244 | 1.497 / 81.5 | element 7 |
| 12 | -7.7673 | 0.4632 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 6.0155 | 0.1592 | 1.651 / 56.2 | element 8 |
| 15 | -0.7872 | 0.0436 | 1.744 / 44.8 | element 9 |
| 16 | -1.9482 | d16 | air |  |
| 17 | -1.3732 | 0.0409 | 1.54814 / 45.8 | element 10 |
| 18 | 3.553 | d18 | air |  |
| 19 | -1.091 | 0.0518 | 1.84667 / 23.8 | element 11 |
| 20 | 1.5214 | 0.2667 | 1.60301 / 65.4 | element 12 |
| 21 | -1.4344 | 0.0408 | air |  |
| 22 | 3.6141 | 0.2924 | 1.834 / 37.2 | element 13 |
| 23 | -1.8215 | 0.1121 | air |  |
| 24 | 2.2577 | 0.0055 | 1.52771 / 41.8 | element 14, asphere |
| 25 | 2.6177 | 0.2063 | 1.63854 / 55.4 | element 15 |
| 26 | -16.6086 | 0.0272 | air |  |
| 27 | infinity | 0.8724 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.706 | 4.338E-02 | -1.803E-02 | 9.033E-02 | -1.174E-01 |
| 24 | -0.0521 | -5.831E-02 | 1.762E-02 | -5.089E-02 | 1.821E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the spaces at the middle and telephoto positions, but not the focal lengths
  there.
