# Wide-angle lens, 10 elements, 19.90392 mm, f/4.29

- lens: US5923479A/example-4
- source: US5923479A
- example: Example 4 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.90392
- f_number: 4.29
- half_field_deg: 29.1475
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 10
elements and 1 aspheric surface. The focal length is 19.90392 mm at f/4.29, with a half field of
29.1475 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive surface is written as in the patent: a layer without thickness that has the index
  1001 at the d line (587.6 nm) and an Abbe number of -3.45. At another wavelength its index minus 1
  grows in proportion to the wavelength.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.1475 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.1428 | 3.5002 | 1.6935 / 53.21 | element 1 |
| 2 | 266.7137 | 0.3009 | air |  |
| 3 | 82.6252 | 1 | 1.651 / 56.16 | element 2 |
| 4 | 20.8409 | 4.9601 | air |  |
| 5 | 293.1384 | 2.0056 | 1.66672 / 48.32 | element 3 |
| 6 | 31.1213 | 16.9947 | air |  |
| 7 | -242.3002 | 2 | 1.7495 / 35.28 | element 4 |
| 8 | -38.6553 | 19.4149 | air |  |
| 9 | infinity | 4.2566 | air | stop |
| 10 | 148.8077 | 2.9991 | 1.744 / 44.78 | element 5 |
| 11 | 20.2679 | 1.7977 | air |  |
| 12 | 24.3637 | 4.5157 | 1.76182 / 26.52 | element 6 |
| 13 | 43.4439 | 2.5559 | air |  |
| 14 | 1817.937 | 4.2645 | 1.51633 / 64.14 | element 7 |
| 15 | -28.0245 | 21.1765 | air |  |
| 16 | -105.3265 | 2.0252 | 1.69895 / 30.13 | element 8 |
| 17 | 44.0869 | 0.3433 | air |  |
| 18 | 46.2314 | 10.0009 | 1.48749 / 70.23 | element 9 |
| 19 | -26.3979 | 1.9937 | air |  |
| 20 | 63.9817 | 4.2885 | 1.51742 / 52.43 | element 10 |
| 21 | -173.5883 | 1.9994 | air |  |
| 22 | 1605000 | 0 | 1001 / -3.45 | diffractive surface, as a layer of very high index, asphere |
| 23 | infinity | 2 | 1.694 / 56.29 | plate that carries the diffractive surface |
| 24 | infinity | 1.5 | air |  |
| 25 | infinity | 18.5 | 1.51633 / 64.14 | filter or prism block |
| 26 | infinity | 1 | air |  |
| 27 | infinity | 50.5 | 1.6968 / 55.53 | filter or prism block |
| 28 | infinity | 1.4994 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | -1 | -4.1789E-10 | -4.0469E-13 | 4.5702E-15 | -7.4266E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.90392 | mm | 0.0796 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 1.4994 | mm | 0.11942352 | printed | Example 4 in text.md |
| fg1 | focal length of the front group, surfaces 1 to 8 |  | -104.403 | mm | 0.835 | printed | Example 4 in text.md |
| fg2 | focal length of the rear group, surfaces 10 to 28, with the diffractive surface |  | 40.403 | mm | 0.323 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms of the diffractive surface belong to that layer and set the spacing of its
  lines.
- The table was read by an AI from the text of the patent and traced before it was taken.
