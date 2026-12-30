# Wide-angle lens with a diffractive surface, 3 elements, 5.0476 mm, f/2.8

- lens: US5978158A/example-9
- source: US5978158A
- example: Example 9, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.0476
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens with a diffractive surface by Olympus Optical Co., Ltd. from the patent
"Phototaking lens system". It has 3 elements with 3 aspheric surfaces. The focal length is 5.0476 mm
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
| 1 | 8.4983 | 1.6512 | 1.49241 / 57.66 | asphere |
| 2 | 2.8359 | 7.0039 | air |  |
| 3 | infinity | 1.0384 | air | stop |
| 4 | 21.9781 | 2.9285 | 1.49241 / 57.66 |  |
| 5 | -5.34 | 2.8248 | air | asphere |
| 6 | 11.6428 | 3.0503 | 1.49241 / 57.66 |  |
| 7 | -1021.0511 | 0 | 1001 / -3.45 | diffractive surface, as a layer of very high index |
| 8 | -1004.8016 | 0.6763 | air | asphere |
| 9 | infinity | 1.6 | 1.51633 / 64.15 | filter or cover plate |
| 10 | infinity | 2.02 | 1.51633 / 64.15 | filter or cover plate |
| 11 | infinity | 1.6 | air |  |
| 12 | infinity | 0.75 | 1.48749 / 70.21 | filter or cover plate |
| 13 | infinity | 1.0248 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.7735E-04 | 4.1743E-05 | -1.5939E-06 | 7.1802E-08 |
| 5 | 0 | 1.0079E-03 | 1.8064E-05 | -1.8681E-05 | 2.1173E-06 |
| 8 | 0 | -9.9672E-08 | 1.7085E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.0476 | mm | 0.0202 | printed | Example 9 in text.md |
| bf | paraxial focus from the last surface |  | 1.0248 | mm | 0.03 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A8 of surface 5 is printed 1.8681E-05 without a minus sign. With it, as in
  example 10 (-1.6553E-05), the longitudinal error at the rim falls from 0.46 to 0.001 mm.
- A4 of surface 8 is printed +9.9672E-08 and given with a minus sign, as in examples 1 and 5, which
  have the same kind of surface. The blur over the field is then three times smaller (rms 0.005
  instead of 0.013 mm). This sign is less certain than the other one.
- The table prints the index 1000 for the diffractive layer, the text 1001. With 1001 the printed
  focal length, image distance and power of the diffractive surface come out, so 1001 is given.
- The aspheric terms of the diffractive layer set the spacing of its lines.
- The text prints no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
