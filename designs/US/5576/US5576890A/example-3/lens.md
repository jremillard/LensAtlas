# Zoom lens, 10 elements, 28.8 to 77.38 mm, f/3.5 to 4.5

- lens: US5576890A/example-3
- source: US5576890A
- example: Numerical Example 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 77.38
- f_number: 3.5 to 4.5
- half_field_deg: 36.9 to 15.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 1 aspheric
surface. The focal length is 28.8 to 77.38 mm at f/3.5 to 4.5, with a half field of 36.9 to 15.6
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.5 | 36.9 | 40.21 | 1.96 | 17.67 | 40.66372 |
| 2 | 52.46 | not given | not given | 12.05 | 9.96 | 9.67 | 48.6626 |
| 3 | 77.38 | 4.5 | 15.6 | 1.58 | 17.96 | 1.67 | 56.65837 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.09 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 27.602 | 6.8 | air |  |
| 3 | -912.555 | 1.6 | 1.7725 / 49.6 | element 2 |
| 4 | 36.134 | 0.1 | air |  |
| 5 | 31.918 | 3.9 | 1.80518 / 25.4 | element 3 |
| 6 | 73.004 | d6 | air |  |
| 7 | 48.711 | 1.5 | 1.84666 / 23.9 | element 4 |
| 8 | 22.792 | 4 | 1.6968 / 55.5 | element 5 |
| 9 | -89.964 | 0.1 | air |  |
| 10 | 31.729 | 3.1 | 1.6968 / 55.5 | element 6 |
| 11 | 248.913 | d11 | air |  |
| 12 | infinity | 1.75 | air | stop |
| 13 | -51.342 | 2.1 | 1.80518 / 25.4 | element 7 |
| 14 | -23.117 | 1.3 | 1.60311 / 60.7 | element 8 |
| 15 | 38.796 | d15 | air |  |
| 16 | 76.641 | 1.3 | 1.84666 / 23.9 | element 9 |
| 17 | 29.24 | 0.45 | air |  |
| 18 | 32.398 | 5 | 1.58313 / 59.4 | element 10 |
| 19 | -45.125 | d19 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | 4.7416E-06 | 3.16871E-08 | -1.19894E-10 | 2.29582E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 52.46 | mm | 0.21 | printed | Numerical Example 3 in text.md |
| f_3 | focal length | position 3 | 77.38 | mm | 0.31 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 10 is printed as 31.279. It is taken as 31.729 (two digits exchanged): with it, and with it
  alone, all three focal lengths follow within 0.01 % (2.6 % off as printed).
- The index of the last glass is printed as 1.5813 with the Abbe number 59.4. It is taken as
  1.58313, as the other examples print it for this Abbe number.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.015 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
