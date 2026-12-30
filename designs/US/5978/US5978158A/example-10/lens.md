# Wide-angle lens with a diffractive surface, 3 elements, 4.9168 mm, f/2.8

- lens: US5978158A/example-10
- source: US5978158A
- example: Example 10, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.9168
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens with a diffractive surface by Olympus Optical Co., Ltd. from the patent
"Phototaking lens system". It has 3 elements with 3 aspheric surfaces. The focal length is 4.9168 mm
at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive surface is written as in the patent (Sweatt model): a layer without thickness that
  has the index 1001 at the d line and an Abbe number of -3.45. At another wavelength its index
  minus 1 grows in proportion to the wavelength.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.0309 | 1.8462 | 1.49241 / 57.66 | asphere |
| 2 | 2.7023 | 5.2608 | air |  |
| 3 | infinity | 1.0005 | air | stop |
| 4 | 18.6613 | 3.1381 | 1.49241 / 57.66 |  |
| 5 | -5.1819 | 2.3912 | air | asphere |
| 6 | 19.9615 | 3.0885 | 1.49241 / 57.66 |  |
| 7 | -19.1145 | 0 | 1001 / -3.45 | diffractive surface, as a layer of very high index |
| 8 | -19.108346 | 1.5465 | air | asphere |
| 9 | infinity | 1.6 | 1.51633 / 64.15 | filter or cover plate |
| 10 | infinity | 2.02 | 1.51633 / 64.15 | filter or cover plate |
| 11 | infinity | 1.6 | air |  |
| 12 | infinity | 0.75 | 1.48749 / 70.21 | filter or cover plate |
| 13 | infinity | 0.9392 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.3275E-04 | 5.6071E-05 | -4.7597E-06 | 1.7171E-07 |
| 5 | 0 | 9.6E-04 | 1.9302E-05 | -1.6553E-05 | 1.9197E-06 |
| 8 | 0 | 8.8415E-08 | 9.8677E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.9168 | mm | 0.0197 | printed | Example 10 in text.md |
| bf | paraxial focus from the last surface |  | 0.9392 | mm | 0.03 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: radius 7 is printed 19.1445. The printed curvature of the diffractive surface
  (C·f = -0.25723) gives -19.114, so it is read as -19.1145. The minus sign of the Abbe number of
  the layer is missing too.
- Radius 8 is printed -19.1084. The power of the diffractive layer hangs on its difference to radius
  7, and four decimals are too few for it. -19.108346 is the value inside the rounding that gives
  the printed share of the power (φDOE/φ).
- The table prints the index 1000 for the diffractive layer, the text 1001. With 1001 the printed
  focal length, image distance and power of the diffractive surface come out, so 1001 is given.
- The aspheric terms of the diffractive layer set the spacing of its lines.
- The text prints no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
