# Zoom lens, 9 elements, 25.5 to 49 mm, f/3.47 to 4.73

- lens: US5668668A/embodiment-21
- source: US5668668A
- example: Embodiment 21, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.5 to 49
- f_number: 3.47 to 4.73
- half_field_deg: 41.28 to 31.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with five lens groups". It has 9
elements and one aspheric surface. The focal length is 25.5 to 49 mm at f/3.47 to 4.73, with a half
field of 41.28 to 31.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 25.5 | 3.47 | 41.28 | 23.11846 | 7.95829 | 0.46783 | 39.736719 |
| 2 | 35 | 4.11 | 31.45 | 10.7069 | 9.59439 | 11.24329 | 39.736735 |
| 3 | 49 | 4.73 | not given | 1.65476 | 3.5147 | 26.37513 | 39.736757 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.6622 | 3 | 1.61272 / 58.5 | element 1 |
| 2 | 14.9036 | 5.9348 | air | asphere |
| 3 | 30.1296 | 2.3751 | 1.79668 / 45.4 | element 2 |
| 4 | 22.5872 | 4.5 | air |  |
| 5 | 22.4103 | 4 | 1.73038 / 25.5 | element 3 |
| 6 | 33.2972 | d6 | air |  |
| 7 | 143.1473 | 1.6 | 1.49782 / 82.5 | element 4 |
| 8 | -38.4004 | d8 | air |  |
| 9 | infinity | 0.5 | air | stop |
| 10 | 21.8482 | 5 | 1.56013 / 47 | element 5 |
| 11 | -55.8544 | 0.9429 | air |  |
| 12 | -28.8504 | 7.5429 | 1.68893 / 31.1 | element 6 |
| 13 | 26.3305 | 1.8333 | air |  |
| 14 | -46.0254 | 2.8452 | 1.59319 / 67.9 | element 7 |
| 15 | -18.8797 | 1.5 | air |  |
| 16 | -91.7202 | 2.13 | 1.49782 / 82.5 | element 8 |
| 17 | -36.7451 | d17 | air |  |
| 18 | 161.9599 | 2 | 1.5168 / 64.1 | element 9 |
| 19 | 432.1271 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.441 | 1.93E-07 | 3.18E-09 | -3E-12 | 8E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.5 | mm | 0.102 | printed | lens table of Embodiment 21 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 21 in text.md |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | lens table of Embodiment 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
