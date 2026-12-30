# Zoom lens, 15 elements, 7.1 to 68.6 mm, f/2.55 to 3.6

- lens: US6449433B2/example-6
- source: US6449433B2
- example: Example 6 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.1 to 68.6
- f_number: 2.55 to 3.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 15 elements and 6
aspheric surfaces. The focal length is 7.1 to 68.6 mm at f/2.55 to 3.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d13 | d20 | d24 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.1 | 2.55 | 0.9 | 40.111 | 0.537 | 0.263 | 4.148 | 2.497996 |
| 2 | 53 | 3.6 | 54.218 | 0.619 | 1.27 | 19.944 | 5.575 | 2.492429 |
| 3 | 68.6 | 3.6 | 57.909 | 0.1 | 1.348 | 27.79 | 2.763 | 2.476059 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.309 | 1.4 | 1.84666 / 23.86 | element 1 |
| 2 | 63.92 | 4.957 | 1.4931 / 83.58 | element 2 |
| 3 | -2566.999 | 0.1 | air |  |
| 4 | 72.424 | 2.914 | 1.4931 / 83.58 | element 3 |
| 5 | 204.372 | d5 | air |  |
| 6 | -2187.849 | 1.2 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 14.815 | 8.614 | air | asphere |
| 8 | -22.207 | 1.5 | 1.84668 / 23.86 | element 5 |
| 9 | -39.485 | 0.1 | air |  |
| 10 | 528.712 | 4.283 | 1.84666 / 23.82 | element 6 |
| 11 | -27.851 | 1.412 | air |  |
| 12 | -19.591 | 1 | 1.4931 / 83.58 | element 7 |
| 13 | -80.805 | d13 | air |  |
| 14 | infinity | 1.2 | air | stop |
| 15 | 20.034 | 3.327 | 1.77112 / 48.87 | element 8, asphere |
| 16 | 2658.231 | 0.1 | air |  |
| 17 | 24.453 | 1.028 | 1.61287 / 33.36 | element 9 |
| 18 | 9.473 | 0.432 | air | asphere |
| 19 | 12.678 | 2.612 | 1.7545 / 51.57 | element 10 |
| 20 | -167.012 | d20 | air |  |
| 21 | -32.395 | 6.981 | 1.64379 / 56.31 | element 11 |
| 22 | -11.929 | 0.1 | air |  |
| 23 | -13.515 | 1.708 | 1.63456 / 31.17 | element 12, asphere |
| 24 | 24.372 | d24 | air | asphere |
| 25 | 19.74 | 4.77 | 1.7985 / 22.6 | element 13 |
| 26 | 13.053 | 0.1 | air |  |
| 27 | 13.309 | 5.694 | 1.68636 / 54.2 | element 14 |
| 28 | -129.207 | d28 | air |  |
| 29 | infinity | 3 | 1.5168 / 64.2 | element 15 |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.9074E-05 | -8.994E-08 | 1.6625E-10 | 0 |
| 7 | 0 | 4.4003E-06 | 9.9743E-09 | 0 | 0 |
| 15 | 0 | -1.1178E-04 | 1.0605E-06 | -2.1375E-08 | 2.224E-10 |
| 18 | 0 | -2.4094E-04 | 1.1663E-06 | -5.7504E-08 | 6.6415E-10 |
| 23 | 0 | 1.2224E-04 | -6.6295E-06 | 7.4249E-08 | 0 |
| 24 | 0 | 2.9363E-04 | -5.703E-06 | 8.0185E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.1 | mm | 0.0284 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 53 | mm | 0.212 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 68.6 | mm | 0.274 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 7.14). The
  printed focal lengths are rounded or belong to slightly other spaces.
- A4 of surface 15 is printed as 0.11178 x 10^-3 and was read as negative: only then do the rays
  meet over the aperture at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
