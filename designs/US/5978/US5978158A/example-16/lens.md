# Wide-angle lens with a diffractive surface, 2 elements, 5.0523 mm, f/2.8

- lens: US5978158A/example-16
- source: US5978158A
- example: Example 16, in text.md
- type: wide-angle lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.0523
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens with a diffractive surface by Olympus Optical Co., Ltd. from the patent
"Phototaking lens system". It has 2 elements with 3 aspheric surfaces. The focal length is 5.0523 mm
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
| 1 | 5.2075 | 1.0142 | 1.49241 / 57.66 | asphere |
| 2 | 2.4698 | 3.5541 | air |  |
| 3 | infinity | 1.9017 | air | stop |
| 4 | 95.5457 | 3.1192 | 1.58423 / 30.49 | asphere |
| 5 | -3.8364 | 0 | 1001 / -3.45 | diffractive surface, as a layer of very high index |
| 6 | -3.836058 | 3.016 | air | asphere |
| 7 | infinity | 1.6 | 1.51633 / 64.15 | filter or cover plate |
| 8 | infinity | 2.02 | 1.51633 / 64.15 | filter or cover plate |
| 9 | infinity | 1.6 | air |  |
| 10 | infinity | 0.75 | 1.48749 / 70.21 | filter or cover plate |
| 11 | infinity | 0.5838 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.1523E-04 | -1.3352E-05 | 5.0095E-06 | 5.6386E-12 |
| 4 | 0 | -4.8364E-03 | -2.1115E-04 | -4.6375E-05 | 6.8037E-06 |
| 6 | 0 | 3.7138E-07 | -4.4845E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.0523 | mm | 0.0202 | printed | Example 16 in text.md |
| bf | paraxial focus from the last surface |  | 0.5838 | mm | 0.03 | printed | Example 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 6 is printed -3.8361. The power of the diffractive layer hangs on its difference to radius
  5, and four decimals are too few for it. -3.836058 is the value inside the rounding that gives the
  printed share of the power (φDOE/φ).
- The table prints the index 1000 for the diffractive layer, the text 1001. With 1001 the printed
  focal length, image distance and power of the diffractive surface come out, so 1001 is given.
- The aspheric terms of the diffractive layer set the spacing of its lines.
- The text prints no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
