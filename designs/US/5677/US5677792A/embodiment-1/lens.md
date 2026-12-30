# Zoom lens, embodiment 1

- lens: US5677792A/embodiment-1
- source: US5677792A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.66
- f_number: 1.85 to 3.59
- half_field_deg: 29.5 to 2.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zooming optical system". It has 15 elements
and 1 aspheric surface. The focal length is 1 to 12.66 mm at f/1.85 to 3.59, with a half field of
29.5 to 2.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d11 | d17 | d22 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 29.5 | 1.13 | 0.19 | 3.85 | 2.3 | 1.729729 |
| 2 | 4.22 | not given | not given | 1.13 | 2.69 | 1.35 | 1.39 | 2.641717 |
| 3 | 12.66 | 3.59 | 2.55 | 1.13 | 3.76 | 0.28 | 2.92 | 1.107926 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.2491 | 0.3011 | 1.60311 / 60.7 | element 1 |
| 2 | 4.8359 | d2 | air |  |
| 3 | infinity | 0.2125 | 1.523 / 58.6 | element 2 |
| 4 | infinity | 0.5845 | 1.4165 / 52.2 | element 3 |
| 5 | infinity | 0.2125 | 1.523 / 58.6 | element 4 |
| 6 | infinity | 0.1417 | air |  |
| 7 | 7.9937 | 0.2125 | 1.84666 / 23.8 | element 5 |
| 8 | 3.9434 | 0.7261 | 1.60311 / 60.7 | element 6 |
| 9 | -189.8373 | 0.0354 | air |  |
| 10 | 4.2844 | 0.5756 | 1.7725 / 49.6 | element 7 |
| 11 | 51.2942 | d11 | air |  |
| 12 | 4.0459 | 0.1063 | 1.883 / 40.8 | element 8 |
| 13 | 1.1525 | 0.4343 | air |  |
| 14 | -1.5931 | 0.1063 | 1.6968 / 55.5 | element 9 |
| 15 | 2.7898 | 0.1594 | air |  |
| 16 | 3.237 | 0.2834 | 1.84666 / 23.8 | element 10 |
| 17 | -8.9972 | d17 | air |  |
| 18 | infinity | 0.21 | air | stop |
| 19 | 4.87464 | 0.673 | 1.58313 / 59.4 | element 11, asphere |
| 20 | -2.7974 | 0.0705 | air |  |
| 21 | -2.2248 | 0.1594 | 1.7725 / 49.6 | element 12 |
| 22 | -3.5587 | d22 | air |  |
| 23 | 7.6081 | 0.124 | 1.84666 / 23.8 | element 13 |
| 24 | 2.2485 | 0.549 | 1.51742 / 52.4 | element 14 |
| 25 | -7.2195 | 0.0354 | air |  |
| 26 | 4.3184 | 0.4073 | 1.51633 / 64.2 | element 15 |
| 27 | -5.8237 | 0.8855 | air |  |
| 28 | infinity | 0.8855 | 1.51633 / 64.2 | glass block |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | -1.06095 | 6.72813E-04 | -1.70127E-03 | 2.73867E-03 | -7.07303E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 4.22 | mm | 0.0169 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 12.66 | mm | 0.0506 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide-angle end. Surfaces 3 to 6 are the
  variable-angle prism that steadies the picture; it is drawn with parallel faces.
- The Abbe number of the last lens is printed 4.2 and read as 64.2, that of the same index elsewhere
  in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
