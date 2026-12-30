# Zoom lens, 12 elements, 28.8 to 92.5 mm, f/3.6 to 4.65

- lens: US4871239A/embodiment-11
- source: US4871239A
- example: Embodiment 11 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 92.5
- f_number: 3.6 to 4.65
- half_field_deg: 36.87 to 14.625
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for minimal lens
system length and minimal aberrations". It has 12 elements and 2 aspheric surfaces. The focal length
is 28.8 to 92.5 mm at f/3.6 to 4.65, with a half field of 36.87 to 14.625 degrees. The table gives 3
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
| 1 | 28.8 | 3.6 | 36.87 | 0.89 | 12.389 | 7.2 | 39.28925 |
| 2 | 50 | 4.1 | 23.365 | 11.865 | 6.197 | 5.4 | 50.8832 |
| 3 | 92.5 | 4.65 | 14.625 | 25.491 | 1 | 4.4 | 60.48271 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.625 | 1.7 | 1.84666 / 23.63 | element 1 |
| 2 | 57.996 | 6.2 | 1.6583 / 58.52 | element 2 |
| 3 | 500 | 0.1 | air |  |
| 4 | 40.639 | 6 | 1.6583 / 58.52 | element 3 |
| 5 | 116.83 | d5 | air |  |
| 6 | 99.702 | 1.3 | 1.807 / 39.71 | element 4, asphere |
| 7 | 14.41 | 6.35 | air |  |
| 8 | -56.294 | 1 | 1.78831 / 47.32 | element 5 |
| 9 | 34.875 | 0.467 | air |  |
| 10 | 25.387 | 5 | 1.78472 / 25.75 | element 6 |
| 11 | -36.65 | 1.94 | air |  |
| 12 | -22.029 | 1 | 1.713 / 53.93 | element 7 |
| 13 | -272.972 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 25.405 | 2.983 | 1.72 / 50.31 | element 8 |
| 16 | -97.843 | 0.221 | air |  |
| 17 | 21.611 | 4.7 | 1.56883 / 56.04 | element 9 |
| 18 | -23 | 0.2 | air |  |
| 19 | -21.351 | 1.97 | 1.80741 / 31.59 | element 10 |
| 20 | 24.028 | d20 | air |  |
| 21 | 36.844 | 6 | 1.61293 / 36.96 | element 11 |
| 22 | -18.089 | 1.646 | air |  |
| 23 | -20.134 | 1.287 | 1.84666 / 23.83 | element 12, asphere |
| 24 | -63.953 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 5.2096E-06 | 0 | 0 | 0 | 0 |
| 23 | 0 | -2.9699E-05 | -1.1511E-07 | -4.1365E-10 | 2.8535E-12 | -2.0266E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 92.5 | mm | 0.37 | printed | Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first value of d13 is printed as 13.389; the printed sum of all distances (71.544) shows that
  12.389 is meant. With it the focal length is 28.80, as printed.
- The image distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
