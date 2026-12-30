# Zoom lens, 12 elements, 28.8 to 82.5 mm, f/3.6 to 4.65

- lens: US4871239A/embodiment-18
- source: US4871239A
- example: Embodiment 18 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 3.6 to 4.65
- half_field_deg: 36.87 to 14.67
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for minimal lens
system length and minimal aberrations". It has 12 elements and 2 aspheric surfaces. The focal length
is 28.8 to 82.5 mm at f/3.6 to 4.65, with a half field of 36.87 to 14.67 degrees. The table gives 3
positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 36.87 | 0.89 | 11.197 | 7.2 | 39.21543 |
| 2 | 50 | 4.1 | 23.365 | 11.12 | 5.156 | 5.4 | 50.65745 |
| 3 | 82.5 | 4.65 | 14.67 | 21.415 | 1 | 4.4 | 59.21377 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.364 | 1.7 | 1.84666 / 23.83 | element 1 |
| 2 | 57.883 | 6.2 | 1.6583 / 58.52 | element 2 |
| 3 | 500 | 0.1 | air |  |
| 4 | 39.913 | 6 | 1.6583 / 58.52 | element 3 |
| 5 | 121.49 | d5 | air |  |
| 6 | 64.572 | 1.3 | 1.807 / 39.71 | element 4 |
| 7 | 13.511 | 6.35 | air |  |
| 8 | -62.147 | 1 | 1.78831 / 47.32 | element 5 |
| 9 | 31.901 | 0.467 | air |  |
| 10 | 23.178 | 5 | 1.78472 / 25.75 | element 6 |
| 11 | -42.637 | 1.94 | air | asphere |
| 12 | -26.616 | 1 | 1.713 / 53.93 | element 7 |
| 13 | 220.456 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 25.405 | 2.983 | 1.72 / 50.31 | element 8 |
| 16 | -118.76 | 0.221 | air |  |
| 17 | 21.174 | 4.7 | 1.56883 / 56.04 | element 9 |
| 18 | -21.794 | 0.2 | air |  |
| 19 | -20.402 | 1.97 | 1.80741 / 31.59 | element 10 |
| 20 | 23.885 | d20 | air |  |
| 21 | 37.873 | 6 | 1.66998 / 39.23 | element 11 |
| 22 | -18.743 | 1.646 | air |  |
| 23 | -20.136 | 1.287 | 1.80518 / 25.43 | element 12, asphere |
| 24 | -68.92 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | -1.6379E-06 | 2.6763E-09 | 1.7684E-11 | 0 | 0 |
| 23 | 0 | -2.9095E-05 | -1.0826E-07 | -3.5103E-10 | 3.312E-12 | -1.7227E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 18 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The term A4 of surface 11 is printed as positive (0.16379 x 10^-5). It must be negative: with -
  the rays of the full aperture meet as in the neighboring embodiments (within 0.3 mm along the
  axis), with + they spread over up to 2.2 mm.
- The image distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
