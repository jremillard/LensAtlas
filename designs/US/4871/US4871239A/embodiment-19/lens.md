# Zoom lens, 12 elements, 28.8 to 82.5 mm, f/3.6 to 4.65

- lens: US4871239A/embodiment-19
- source: US4871239A
- example: Embodiment 19 in text.md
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
| 1 | 28.8 | 3.6 | 36.87 | 0.89 | 11.149 | 7.2 | 39.18446 |
| 2 | 50 | 4.1 | 23.365 | 11.088 | 5.136 | 5.4 | 50.59973 |
| 3 | 82.5 | 4.65 | 14.67 | 21.361 | 1 | 4.4 | 59.13899 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.882 | 1.7 | 1.84666 / 23.83 | element 1 |
| 2 | 57.979 | 6.2 | 1.6583 / 58.52 | element 2 |
| 3 | 500 | 0.1 | air |  |
| 4 | 40.05 | 6 | 1.6583 / 58.52 | element 3 |
| 5 | 123.448 | d5 | air |  |
| 6 | 61.187 | 1.3 | 1.807 / 39.71 | element 4 |
| 7 | 13.501 | 6.35 | air |  |
| 8 | -60.77 | 1 | 1.78831 / 47.32 | element 5 |
| 9 | 33.074 | 0.467 | air |  |
| 10 | 22.964 | 5 | 1.78472 / 25.75 | element 6 |
| 11 | -43.908 | 1.94 | air |  |
| 12 | -26.877 | 1 | 1.713 / 53.93 | element 7, asphere |
| 13 | 162.807 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 25.59 | 2.983 | 1.72 / 50.31 | element 8 |
| 16 | -119.701 | 0.221 | air |  |
| 17 | 21.055 | 4.7 | 1.56883 / 56.04 | element 9 |
| 18 | -21.854 | 0.2 | air |  |
| 19 | -20.449 | 1.97 | 1.80741 / 31.59 | element 10 |
| 20 | 23.883 | d20 | air |  |
| 21 | 37.603 | 6 | 1.66998 / 39.23 | element 11 |
| 22 | -18.79 | 1.646 | air |  |
| 23 | -20.206 | 1.287 | 1.80518 / 25.43 | element 12, asphere |
| 24 | -67.169 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | 0 | 5.654E-07 | -2.0767E-09 | -1.9733E-11 | 0 | 0 |
| 23 | 0 | -2.8768E-05 | -1.0685E-07 | -3.4354E-10 | 3.3582E-12 | -1.7368E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 19 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 19 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
