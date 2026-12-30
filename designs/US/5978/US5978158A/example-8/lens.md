# Wide-angle lens with a diffractive surface, 3 elements, 5.1587 mm, f/2.8

- lens: US5978158A/example-8
- source: US5978158A
- example: Example 8, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.1587
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens with a diffractive surface by Olympus Optical Co., Ltd. from the patent
"Phototaking lens system". It has 3 elements with 3 aspheric surfaces. The focal length is 5.1587 mm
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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.6201 | 2.2412 | 1.49241 / 57.66 | asphere |
| 2 | 261.4476 | 0.15 | air |  |
| 3 | 19.059 | 0.7 | 1.49241 / 57.66 |  |
| 4 | 2.6155 | 3.7498 | air |  |
| 5 | infinity | 2.9187 | air | stop |
| 6 | 18.914 | 3.3951 | 1.6779 / 55.33 |  |
| 7 | -5.2254 | 1.4776 | air | asphere |
| 8 | 78000 | 0 | 1001 / -3.45 | diffractive surface, as a layer of very high index, asphere |
| 9 | infinity | 1.5 | 1.49241 / 57.66 | plate that carries the diffractive surface |
| 10 | infinity | 1.15 | air |  |
| 11 | infinity | 1.6 | 1.51633 / 64.15 | filter or cover plate |
| 12 | infinity | 2.02 | 1.51633 / 64.15 | filter or cover plate |
| 13 | infinity | 1.6 | air |  |
| 14 | infinity | 0.75 | 1.48749 / 70.21 | filter or cover plate |
| 15 | infinity | 0.9899 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.5131E-04 | -7.5155E-06 | 5.3923E-07 | -1.7821E-08 |
| 7 | 0 | 1.5188E-03 | -4.5506E-06 | 3.738E-07 | 2.0762E-09 |
| 8 | 0 | 3.2781E-07 | -2.621E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.1587 | mm | 0.0206 | printed | Example 8 in text.md |
| bf | paraxial focus from the last surface |  | 0.9899 | mm | 0.031 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the index 1000 for the diffractive layer, the text 1001. With 1001 the printed
  focal length, image distance and power of the diffractive surface come out, so 1001 is given.
- The aspheric terms of the diffractive layer set the spacing of its lines.
- The text prints no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
