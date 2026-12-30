# Wide-angle lens with a diffractive surface, 2 elements, 5.0984 mm, f/2.8

- lens: US5978158A/example-1
- source: US5978158A
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.0984
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens with a diffractive surface by Olympus Optical Co., Ltd. from the patent
"Phototaking lens system". It has 2 elements with 3 aspheric surfaces. The focal length is 5.0984 mm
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
| 1 | 7.7397 | 1.0961 | 1.53996 / 59.45 | asphere |
| 2 | 2.6947 | 4.4445 | air |  |
| 3 | infinity | 2.8391 | air | stop |
| 4 | 11.151 | 4.0008 | 1.53996 / 59.45 |  |
| 5 | -4.9152 | 1.4514 | air | asphere |
| 6 | infinity | 2 | 1.45851 / 66.75 | plate that carries the diffractive surface |
| 7 | infinity | 0 | 1001 / -3.45 | diffractive surface, as a layer of very high index |
| 8 | -77800 | 1.4877 | air | asphere |
| 9 | infinity | 1.6 | 1.51633 / 64.15 | filter or cover plate |
| 10 | infinity | 2.02 | 1.51633 / 64.15 | filter or cover plate |
| 11 | infinity | 1.6 | air |  |
| 12 | infinity | 0.75 | 1.48749 / 70.21 | filter or cover plate |
| 13 | infinity | 1.2098 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.1852E-03 | -2.0846E-05 | 4.6474E-06 | -9.289E-08 |
| 5 | 0 | 1.9697E-03 | 1.4761E-06 | 3.3153E-07 | 6.0026E-08 |
| 8 | -1 | -3.2821E-07 | 2.806E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.0984 | mm | 0.0204 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 1.2098 | mm | 0.031 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the index 1000 for the diffractive layer, the text 1001. With 1001 the printed
  focal length, image distance and power of the diffractive surface come out, so 1001 is given.
- The aspheric terms of the diffractive layer set the spacing of its lines.
- The text prints no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
