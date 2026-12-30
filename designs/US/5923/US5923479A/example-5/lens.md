# Wide-angle lens, 11 elements, 20.08897 mm, f/4.29

- lens: US5923479A/example-5
- source: US5923479A
- example: Example 5 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.08897
- f_number: 4.29
- half_field_deg: 28.9225
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 11
elements and 1 aspheric surface. The focal length is 20.08897 mm at f/4.29, with a half field of
28.9225 degrees.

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
- Half field: 28.9225 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.4872 | 3.5215 | 1.7859 / 44.2 | element 1 |
| 2 | 8668.3486 | 0.4329 | air |  |
| 3 | 57.607 | 0.9722 | 1.48749 / 70.23 | element 2 |
| 4 | 17.5453 | 6.6586 | air |  |
| 5 | -83.0836 | 1 | 1.717 / 47.92 | element 3 |
| 6 | 29.2751 | 9.4332 | air |  |
| 7 | -709.652 | 2.9624 | 1.717 / 47.92 | element 4 |
| 8 | -40.9467 | 26.0911 | air |  |
| 9 | infinity | 2.1833 | air | stop |
| 10 | 441.2731 | 1.1848 | 1.72 / 46.04 | element 5 |
| 11 | 23.5649 | 2.7936 | air |  |
| 12 | 32.4575 | 4.7936 | 1.72825 / 28.46 | element 6 |
| 13 | 219.486 | 2.7003 | air |  |
| 14 | -136.4942 | 3.0558 | 1.51633 / 64.14 | element 7 |
| 15 | -24.8593 | 20.4303 | air |  |
| 16 | 132.5575 | 9.9762 | 1.48749 / 70.23 | element 8 |
| 17 | -22.1073 | 1.3989 | 1.762 / 40.1 | element 9 |
| 18 | 51.8573 | 0.4088 | air |  |
| 19 | 53.4849 | 12.2885 | 1.48749 / 70.23 | element 10 |
| 20 | -27.4506 | 1.4997 | air |  |
| 21 | 71.3748 | 4.688 | 1.51823 / 58.9 | element 11 |
| 22 | -140.8943 | 1.4915 | air |  |
| 23 | 1902000 | 0 | 1001 / -3.45 | diffractive surface, as a layer of very high index, asphere |
| 24 | infinity | 2 | 1.694 / 56.29 | plate that carries the diffractive surface |
| 25 | infinity | 1.5 | air |  |
| 26 | infinity | 18.5 | 1.51633 / 64.14 | filter or prism block |
| 27 | infinity | 1 | air |  |
| 28 | infinity | 50.5 | 1.6968 / 55.53 | filter or prism block |
| 29 | infinity | 1.4998 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | -1 | -3.3017E-10 | 8.2694E-14 | 7.9035E-16 | -1.2068E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.08897 | mm | 0.0804 | printed | Example 5 in text.md |
| bf | paraxial focus from the last surface |  | 1.4998 | mm | 0.12053382 | printed | Example 5 in text.md |
| fg1 | focal length of the front group, surfaces 1 to 8 |  | -50.649 | mm | 0.405 | printed | Example 5 in text.md |
| fg2 | focal length of the rear group, surfaces 10 to 29, with the diffractive surface |  | 43.115 | mm | 0.345 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms of the diffractive surface belong to that layer and set the spacing of its
  lines.
- The table was read by an AI from the text of the patent and traced before it was taken.
