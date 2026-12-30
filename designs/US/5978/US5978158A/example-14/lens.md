# Wide-angle lens with a diffractive surface, 2 elements, 5.1998 mm, f/2.8

- lens: US5978158A/example-14
- source: US5978158A
- example: Example 14, in text.md
- type: wide-angle lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.1998
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens with a diffractive surface by Olympus Optical Co., Ltd. from the patent
"Phototaking lens system". It has 2 elements with 4 aspheric surfaces. The focal length is 5.1998 mm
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
| 1 | 10.0529 | 0.8177 | 1.52542 / 55.78 | asphere |
| 2 | 4.1302 | 7.7846 | air | asphere |
| 3 | infinity | 2.1456 | air | stop |
| 4 | 11.5464 | 2.0451 | 1.52542 / 55.78 | asphere |
| 5 | -5.2476 | 0 | 1001 / -3.45 | diffractive surface, as a layer of very high index |
| 6 | -5.247278 | 3 | air | asphere |
| 7 | infinity | 1.6 | 1.51633 / 64.15 | filter or cover plate |
| 8 | infinity | 2.02 | 1.51633 / 64.15 | filter or cover plate |
| 9 | infinity | 1.6 | air |  |
| 10 | infinity | 0.75 | 1.48749 / 70.21 | filter or cover plate |
| 11 | infinity | 1.2128 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.2286E-03 | -3.3614E-04 | 2.2964E-05 | -5.8357E-07 |
| 2 | 0 | 8.3847E-03 | -5.9485E-05 | 8.4662E-06 | 4.3637E-06 |
| 4 | 0 | -1.4591E-03 | 6.0927E-05 | -6.4239E-05 | 8.9952E-06 |
| 6 | 0 | 4.3366E-07 | -4.5855E-08 | 1.9687E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.1998 | mm | 0.0208 | printed | Example 14 in text.md |
| bf | paraxial focus from the last surface |  | 1.2128 | mm | 0.031 | printed | Example 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 6 is printed -5.2473. The power of the diffractive layer hangs on its difference to radius
  5, and four decimals are too few for it. -5.247278 is the value inside the rounding that gives the
  printed share of the power (φDOE/φ).
- The table prints the index 1000 for the diffractive layer, the text 1001. With 1001 the printed
  focal length, image distance and power of the diffractive surface come out, so 1001 is given.
- The aspheric terms of the diffractive layer set the spacing of its lines.
- The text prints no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
