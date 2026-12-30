# Projection lens, 9 elements, 8.81 mm, f/2.34

- lens: US7460307B2/table-2
- source: US7460307B2
- example: Table 2 in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.81
- f_number: 2.34
- half_field_deg: 45.35
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Panasonic for a projector. The rows run from the screen side to the display. It
has 9 elements and 4 aspheric surfaces. The focal length is 8.81 mm at f/2.34, with a half field of
45.35 degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 640 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.66 | 3 | 1.58913 / 61.3 | element 1 |
| 2 | 25.254 | 12.98 | air |  |
| 3 | 168.753 | 6 | 1.525 / 56 | element 2, asphere |
| 4 | 17.253 | 69.57 | air | asphere |
| 5 | 25.952 | 2.48 | 1.72825 / 28.3 | element 3 |
| 6 | 267.42 | 1.7 | air |  |
| 7 | infinity | 12.18 | air | stop |
| 8 | -30.732 | 1 | 1.8045 / 39.6 | element 4 |
| 9 | 38.888 | 5.35 | 1.497 / 81.6 | element 5 |
| 10 | -21.306 | 1.2 | air |  |
| 11 | -27.254 | 3 | 1.525 / 56 | element 6, asphere |
| 12 | -38.151 | 0.2 | air | asphere |
| 13 | -49.483 | 1.2 | 1.80518 / 25.5 | element 7 |
| 14 | 48.962 | 6.25 | 1.497 / 81.6 | element 8 |
| 15 | -24.213 | 0.2 | air |  |
| 16 | 68.036 | 7.4 | 1.48749 / 70.4 | element 9 |
| 17 | -22.452 | 0.9 | air |  |
| 18 | infinity | 30 | 1.51633 / 64.1 | glass block or cover glass |
| 19 | infinity | 9.50095 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 27.7686 | 5.38419E-06 | -1.59833E-08 | 1.68962E-11 | -9.99602E-15 |
| 4 | -1.3507 | 1.10062E-05 | -3.01253E-08 | -2.07365E-11 | 3.67751E-14 |
| 11 | -0.7178 | -1.10172E-04 | 5.28612E-07 | -3.62993E-09 | 2.15369E-11 |
| 12 | -8.966 | -5.69466E-05 | 5.17429E-07 | -1.37044E-09 | 7.02016E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.81 | mm | 0.0352 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table lists the ten indices one below the other, lens by lens, and not beside their surfaces.
  Read this way the focal length is 8.81 as printed. Stop: the plane surface 7, as told in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
