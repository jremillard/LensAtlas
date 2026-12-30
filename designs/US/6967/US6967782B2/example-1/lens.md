# Wide and fast zoom lens for an electronic camera, 7-21 mm, f/2, example 1

- lens: US6967782B2/example-1
- source: US6967782B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 21
- f_number: 2.0442 to 2.7301
- half_field_deg: 38.15 to 14.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 15 elements and 3 aspheric
surfaces. The focal length is 7 to 21 mm at f/2.0442 to 2.7301, with a half field of 38.15 to 14.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d18 | d21 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7 | 2.0442 | 38.15 | 37.57075 | 2.1 | 13.40047 | 3 | 2.4 | -8.02852e-05 |
| 2 | 13.7004 | 2.2396 | 21.9 | 9.72435 | 7.59133 | 7.90914 | 3.05679 | 7.83454 | -0.0001220608 |
| 3 | 21 | 2.7301 | 14.7 | 2 | 13.50047 | 2 | 2.94574 | 13.85472 | -0.0001830635 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.7296 | 7.5 | 1.6968 / 55.53 | element 1 |
| 2 | 287.8496 | 0.2 | air |  |
| 3 | 47.8618 | 1.5 | 1.7725 / 49.6 | element 2 |
| 4 | 16.3969 | 11 | air |  |
| 5 | -75.9174 | 1.5 | 1.56384 / 60.67 | element 3, asphere |
| 6 | 16.5686 | 6 | 1.84666 / 23.78 | element 4 |
| 7 | 28.6535 | d7 | air |  |
| 8 | -34.1397 | 0.9 | 1.7552 / 27.51 | element 5 |
| 9 | 47.2127 | 4 | 1.57099 / 50.8 | element 6 |
| 10 | -69.1396 | 0.2 | air |  |
| 11 | 18.4227 | 3.5 | 1.58913 / 61.14 | element 7, asphere |
| 12 | -29.3472 | d12 | air |  |
| 13 | infinity | 2.7647 | air | stop |
| 14 | -23.9786 | 2.5 | 1.801 / 34.97 | element 8 |
| 15 | -12.2274 | 1 | 1.51823 / 58.9 | element 9 |
| 16 | 24.7381 | d16 | air |  |
| 17 | 125.9661 | 2.5 | 1.6968 / 55.53 | element 10 |
| 18 | -45.3982 | d18 | air | asphere |
| 19 | 22.9888 | 6 | 1.58913 / 61.14 | element 11 |
| 20 | -15.7476 | 1.2 | 1.80518 / 25.42 | element 12 |
| 21 | -47.3187 | d21 | air |  |
| 22 | infinity | 17 | 1.51633 / 64.14 | element 13 |
| 23 | infinity | 1 | air |  |
| 24 | infinity | 1.6 | 1.54771 / 62.84 | element 14 |
| 25 | infinity | 1 | air |  |
| 26 | infinity | 0.75 | 1.52249 / 59.84 | element 15 |
| 27 | infinity | 0.8638 | air |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 1.0781E-05 | 1.627E-08 | 0 |
| 11 | 0 | -5.8866E-05 | -1.5919E-07 | 1.9936E-09 |
| 18 | 0 | -1.7356E-06 | 1.3962E-07 | -1.7316E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7 | mm | 0.028 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 13.7004 | mm | 0.0548 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | Example 1 in text.md |
| image | image distance | from the last surface, position 1 | 0 | mm | 0.01 | printed | the table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last rows are the prism, filters and cover glass of the camera. The patent also prints spaces
  for an object at 200 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
