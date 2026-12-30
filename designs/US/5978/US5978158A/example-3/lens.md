# Wide-angle lens with a diffractive surface, 2 elements, 5.1138 mm, f/2.84

- lens: US5978158A/example-3
- source: US5978158A
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.1138
- f_number: 2.84
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens with a diffractive surface by Olympus Optical Co., Ltd. from the patent
"Phototaking lens system". It has 2 elements with 3 aspheric surfaces. The focal length is 5.1138 mm
at f/2.84.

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
| 1 | 6.6382 | 0.8404 | 1.51633 / 64.15 | asphere |
| 2 | 3.3423 | 8.4844 | air |  |
| 3 | infinity | 1.3659 | air | stop |
| 4 | 17.8782 | 4.0742 | 1.76182 / 26.52 |  |
| 5 | -7.8959 | 1.0026 | air | asphere |
| 6 | 40680 | 0 | 1001 / -3.45 | diffractive surface, as a layer of very high index, asphere |
| 7 | infinity | 2 | 1.52542 / 55.78 | plate that carries the diffractive surface |
| 8 | infinity | 1.08 | air |  |
| 9 | infinity | 1.6 | 1.51633 / 64.15 | filter or cover plate |
| 10 | infinity | 2.02 | 1.51633 / 64.15 | filter or cover plate |
| 11 | infinity | 1.6 | air |  |
| 12 | infinity | 0.75 | 1.48749 / 70.21 | filter or cover plate |
| 13 | infinity | 0.722 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.1003E-04 | 2.0208E-05 | -4.4085E-07 | 8.0261E-08 |
| 5 | 0 | 5.9674E-04 | -2.4189E-05 | -3.0128E-06 | 1.6469E-07 |
| 6 | 0 | 8.0194E-08 | -3.6732E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.11384 | mm | 0.0205 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 0.722 | mm | 0.031 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the index 1000 for the diffractive layer, the text 1001. With 1001 the printed
  focal length, image distance and power of the diffractive surface come out, so 1001 is given.
- The aspheric terms of the diffractive layer set the spacing of its lines.
- The text prints no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
