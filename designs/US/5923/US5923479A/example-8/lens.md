# Wide-angle lens, 9 elements, 18.09953 mm, f/2.8

- lens: US5923479A/example-8
- source: US5923479A
- example: Example 8 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.09953
- f_number: 2.8
- half_field_deg: 31.52
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 9
elements and 1 aspheric surface. The focal length is 18.09953 mm at f/2.8, with a half field of
31.52 degrees.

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
- Half field: 31.52 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.2742 | 6 | 1.48749 / 70.23 | element 1 |
| 2 | -531.9848 | 3.5 | air |  |
| 3 | 89.5725 | 3 | 1.51633 / 64.14 | element 2 |
| 4 | 24.4244 | 7.1664 | air |  |
| 5 | -554.3703 | 3.5113 | 1.62041 / 60.28 | element 3 |
| 6 | 29.8152 | 21.9833 | air |  |
| 7 | -484.2359 | 6.365 | 1.76182 / 26.52 | element 4 |
| 8 | -63.0567 | 35.5037 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 47.6645 | 1.3 | 1.7495 / 35.28 | element 5 |
| 11 | 28.2495 | 3.2818 | air |  |
| 12 | -95.7621 | 6.9451 | 1.78472 / 25.68 | element 6 |
| 13 | -72.9705 | 8.3344 | air |  |
| 14 | 44.3748 | 5.2658 | 1.48749 / 70.23 | element 7 |
| 15 | -57.8329 | 11.4051 | air |  |
| 16 | 45.0036 | 1.5 | 1.76182 / 26.52 | element 8 |
| 17 | 27.9254 | 2.4529 | air |  |
| 18 | 39.948 | 5.2851 | 1.48749 / 70.23 | element 9 |
| 19 | -61.0752 | 1.2 | air |  |
| 20 | 1483000 | 0 | 1001 / -3.45 | diffractive surface, as a layer of very high index, asphere |
| 21 | infinity | 2 | 1.694 / 56.29 | plate that carries the diffractive surface |
| 22 | infinity | 1.5 | air |  |
| 23 | infinity | 10 | 1.51633 / 64.14 | filter or prism block |
| 24 | infinity | 1 | air |  |
| 25 | infinity | 50 | 1.58267 / 46.42 | filter or prism block |
| 26 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | -1 | -3.4883E-10 | 1.1676E-12 | -2.048E-15 | 1.3357E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.09953 | mm | 0.0724 | printed | Example 8 in text.md |
| bf | paraxial focus from the last surface |  | 1.5 | mm | 0.10859718 | printed | Example 8 in text.md |
| fg1 | focal length of the front group, surfaces 1 to 8 |  | -76.708 | mm | 0.614 | printed | Example 8 in text.md |
| fg2 | focal length of the rear group, surfaces 10 to 26, with the diffractive surface |  | 40.64 | mm | 0.325 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms of the diffractive surface belong to that layer and set the spacing of its
  lines.
- The table was read by an AI from the text of the patent and traced before it was taken.
