# Zoom lens, 7 elements, 39.129 to 101.69 mm, f/4.6 to 9.1

- lens: US5576891A/embodiment-21
- source: US5576891A
- example: Embodiment 21 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.129 to 101.69
- f_number: 4.6 to 9.1
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
2 aspheric surfaces. The focal length is 39.129 to 101.69 mm at f/4.6 to 9.1, with a half field of
28.4 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39.129 | 4.6 | 28.4 | 16.35 | 6.997644 |
| 2 | 63.089 | not given | not given | 7.8 | 31.41871 |
| 3 | 101.69 | 9.1 | 12 | 2.5 | 70.76079 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.107 | 2.1 | 1.58144 / 40.89 | element 1 |
| 2 | 50.837 | 1.74 | air |  |
| 3 | -16.414 | 1.5 | 1.883 / 40.8 | element 2 |
| 4 | 22.454 | 0.1 | air |  |
| 5 | 19.663 | 5 | 1.58913 / 61.25 | element 3 |
| 6 | -18.564 | 0.65 | air |  |
| 7 | 66.295 | 3.24 | 1.58313 / 59.46 | element 4 |
| 8 | -21.374 | 0.5 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -109.479 | 3.21 | 1.70154 / 41.15 | element 5 |
| 11 | -22.334 | 2.78 | air | asphere |
| 12 | -14.298 | 1.5 | 1.7433 / 49.22 | element 6 |
| 13 | 380.43 | 3.33 | air |  |
| 14 | -20.773 | 1.5 | 1.5168 / 64.2 | element 7 |
| 15 | -31.327 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.64377 | 1.52879E-06 | -6.91771E-08 | 5.44751E-09 | -3.38869E-11 |
| 11 | 0.58382 | -1.36765E-05 | 1.40541E-08 | -1.31303E-09 | 4.95622E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.129 | mm | 0.157 | printed | Embodiment 21 in text.md |
| f_2 | focal length | position 2 | 63.089 | mm | 0.252 | printed | Embodiment 21 in text.md |
| f_3 | focal length | position 3 | 101.69 | mm | 0.407 | printed | Embodiment 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 13 is printed as -380.430. Used here: 380.430. Then all focal lengths fit
  within 0.01 %; as printed they are 7 to 22 % off.
- The table was read by an AI from the text of the patent and traced before it was taken.
