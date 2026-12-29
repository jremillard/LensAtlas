# Zoom lens, 4 elements, 8 to 16.01 mm, f/2.8

- lens: US4999007A/embodiment-13
- source: US4999007A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 16.01
- f_number: 2.8
- half_field_deg: 27.7 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 4 elements
and one aspheric surface. The focal length is 8 to 16.01 mm at f/2.8, with a half field of 27.7 to
14.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d5 | d7 | d9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8 | 2.8 | 27.7 | 28.223 | 1 | 5.896 | 0.203 | 14.999072 |
| 2 | 12 | 2.8 | not given | 16.488 | 8.147 | 5.379 | 0.22 | 15.498505 |
| 3 | 16.01 | 2.8 | 14.7 | 2.082 | 8.407 | 1.2 | 0.81 | 19.094321 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.6593 | 1 | 1.54771 / 62.83 | element 1 |
| 2 | 12.2064 | d2 | air |  |
| 3 | 24.4554 | 2.0937 | 1.6968 / 55.52 | element 2 |
| 4 | -41.7224 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -6.3847 | 0.9 | 1.78472 / 25.68 | element 3 |
| 7 | -46.282 | d7 | air |  |
| 8 | 32.9816 | 1.5804 | 1.7725 / 49.66 | element 4 |
| 9 | -7.0263 | d9 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | 3.4472E-04 | 8.7251E-06 | -6.3995E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 16.01 | mm | 0.064 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
