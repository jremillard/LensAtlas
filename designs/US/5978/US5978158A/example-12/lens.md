# Wide-angle lens with a diffractive surface, 3 elements, 5.15 mm, f/2.8

- lens: US5978158A/example-12
- source: US5978158A
- example: Example 12, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.15
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens with a diffractive surface by Olympus Optical Co., Ltd. from the patent
"Phototaking lens system". It has 3 elements with 2 aspheric surfaces. The focal length is 5.15 mm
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
| 1 | 5.6204 | 1.7029 | 1.49241 / 57.66 | asphere |
| 2 | 2.5562 | 5.3358 | air |  |
| 3 | infinity | 1.2757 | air | stop |
| 4 | -13.1472 | 1.8755 | 1.84666 / 23.78 |  |
| 5 | -6.5113 | 0.3 | air |  |
| 6 | 10.9908 | 4.0411 | 1.49241 / 57.66 |  |
| 7 | -12.029 | 0 | 1001 / -3.45 | diffractive surface, as a layer of very high index |
| 8 | -12.025651 | 1.5 | air | asphere |
| 9 | infinity | 1.6 | 1.51633 / 64.15 | filter or cover plate |
| 10 | infinity | 2.02 | 1.51633 / 64.15 | filter or cover plate |
| 11 | infinity | 1.6 | air |  |
| 12 | infinity | 0.75 | 1.48749 / 70.21 | filter or cover plate |
| 13 | infinity | 0.9505 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.0173E-04 | 9.5387E-05 | -8.0095E-06 | 4.3187E-07 |
| 8 | 0 | 3.6488E-07 | 3.2784E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.15 | mm | 0.0206 | printed | Example 12 in text.md |
| bf | paraxial focus from the last surface |  | 0.9505 | mm | 0.031 | printed | Example 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: radius 4 is printed 13.1472, radius 7 12.0290 and radius 8 12.0257, all
  without a minus sign. The printed values (R1+R2)/(R1-R2) = 2.96241 and C·f = -0.42813 need the
  minus signs, and with them the printed focal length and image distance come out.
- Radius 8 is printed 12.0257. The power of the diffractive layer hangs on its difference to radius
  7, and four decimals are too few for it. -12.025651 is the value inside the rounding that gives
  the printed share of the power (φDOE/φ).
- The table prints the index 1000 for the diffractive layer, the text 1001. With 1001 the printed
  focal length, image distance and power of the diffractive surface come out, so 1001 is given.
- The aspheric terms of the diffractive layer set the spacing of its lines.
- The text prints no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
