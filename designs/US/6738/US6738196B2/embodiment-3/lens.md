# Projection lens, 14 elements, 1 mm

- lens: US6738196B2/embodiment-3
- source: US6738196B2
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 14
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
correction and projection optical apparatus using it". It has 14 elements and one aspheric surface.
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
- Stop: surface 12.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d17 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.4739 | 0.328 | 0.397 | 0.3096 | 0.486307 |
| 2 | not given | not given | not given | 0.382 | 0.2452 | 0.5903 | 0.2909 | 0.486361 |
| 3 | not given | not given | not given | 0.3013 | 0.2167 | 0.8008 | 0.1897 | 0.486331 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6072 | 0.0844 | 1.801 / 35 | element 1 |
| 2 | 1.0271 | 0.1524 | air |  |
| 3 | 2.6389 | 0.0708 | 1.834 / 37.2 | element 2 |
| 4 | 1.2132 | 0.2434 | air |  |
| 5 | -2.5631 | 0.0626 | 1.72916 / 54.7 | element 3 |
| 6 | 3.4426 | d6 | air |  |
| 7 | 10.0372 | 0.2165 | 1.7725 / 49.6 | element 4 |
| 8 | -2.4547 | 0.0068 | air |  |
| 9 | 2.9188 | 0.0653 | 1.57501 / 41.5 | element 5 |
| 10 | 1.6581 | 0.2292 | 1.816 / 46.6 | element 6 |
| 11 | -10.1866 | 0.5172 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 6.3095 | 0.2627 | 1.64 / 60.1 | element 7 |
| 14 | -0.7905 | 0.0436 | 1.72 / 42 | element 8 |
| 15 | -1.9157 | d15 | air |  |
| 16 | -1.4753 | 0.0408 | 1.60342 / 38 | element 9 |
| 17 | 5.8621 | d17 | air |  |
| 18 | -1.0593 | 0.0517 | 1.84667 / 23.8 | element 10 |
| 19 | 1.5571 | 0.2744 | 1.56384 / 60.7 | element 11 |
| 20 | -1.46 | 0.0068 | air |  |
| 21 | 3.5899 | 0.3113 | 1.834 / 37.2 | element 12 |
| 22 | -1.6946 | 0.0174 | air |  |
| 23 | 2.4423 | 0.0082 | 1.52771 / 41.8 | element 13, asphere |
| 24 | 3.1161 | 0.2062 | 1.63854 / 55.4 | element 14 |
| 25 | -8.0842 | 0.0272 | air |  |
| 26 | infinity | 0.8716 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | -0.0148 | -7.661E-02 | 9.505E-03 | -4.604E-02 | 9.532E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the spaces at the middle and telephoto positions, but not the focal lengths
  there.
