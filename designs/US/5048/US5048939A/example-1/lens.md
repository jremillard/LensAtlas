# Zoom lens, 11 elements, 9 to 49.6 mm, f/1.4

- lens: US5048939A/example-1
- source: US5048939A
- example: NUMERICAL EXAMPLE 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 49.6
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Hitachi for video cameras, with five groups. The front group moves for focusing. It
has 11 elements, 2 aspheric surfaces and a quartz plate. The focal length is 9 to 49.6 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d12 | d23 |
|---|---|---|---|---|---|
| 1 | 9 | 0.54 | 16.2 | 4.98 | 1.460702 |
| 2 | 32.6 | 15.42 | 1.92 | 4.38 | 1.461396 |
| 3 | 49.6 | 18.24 | 2.52 | 0.95 | 1.47089 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.6 | 0.9 | 1.8467 / 23.9 | element 1 |
| 2 | 28.92 | 6.5 | 1.5891 / 61.3 | element 2 |
| 3 | -97.39 | 0.2 | air |  |
| 4 | 24.91 | 3.2 | 1.5891 / 61.3 | element 3 |
| 5 | 54.74 | d5 | air |  |
| 6 | 23.4 | 0.85 | 1.7432 / 49.3 | element 4 |
| 7 | 9.91 | 3.41 | air |  |
| 8 | -15.28 | 0.85 | 1.7432 / 49.3 | element 5 |
| 9 | 10.79 | 2.72 | 1.8467 / 23.9 | element 6 |
| 10 | 353 | d10 | air |  |
| 11 | -16.06 | 0.85 | 1.7234 / 38 | element 7 |
| 12 | -71.54 | d12 | air |  |
| 13 | 15.43 | 3.7 | 1.5891 / 61.3 | element 8, asphere |
| 14 | -78.11 | 0.84 | air |  |
| 15 | infinity | 3.2 | air | stop |
| 16 | 16.31 | 4 | 1.713 / 53.9 | element 9 |
| 17 | -71.84 | 0.3 | air |  |
| 18 | 35.6 | 0.85 | 1.8052 / 25.4 | element 10 |
| 19 | 9.289 | 1.3 | air |  |
| 20 | 12.53 | 3.4 | 1.5891 / 61.3 | element 11 |
| 21 | -55.83 | 11 | air | asphere |
| 22 | infinity | 5.78 | 1.5231 / 58.5 | quartz plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -1.2439 | -6.699E-05 | 1.5041E-08 | 1.9326E-09 | -1.8537E-11 |
| 21 | -79.747 | 2.9723E-05 | -6.0889E-08 | -1.7263E-09 | 1.1177E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | NUMERICAL EXAMPLE 1 in text.md |
| f_2 | focal length | position 2 | 32.6 | mm | 0.13 | printed | NUMERICAL EXAMPLE 1 in text.md |
| f_3 | focal length | position 3 | 49.6 | mm | 0.198 | printed | NUMERICAL EXAMPLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints r12 = 71.54. With -71.54 the three printed focal lengths follow and the image
  stays in place; example 4 has -71.76 in the same place. The minus sign was lost.
- The table was read by an AI from the text of the patent and traced before it was taken.
