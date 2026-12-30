# Wide-angle lens with a diffractive surface, 2 elements, 5.0346 mm, f/2.8

- lens: US5978158A/example-4
- source: US5978158A
- example: Example 4, in text.md
- type: wide-angle lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.0346
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens with a diffractive surface by Olympus Optical Co., Ltd. from the patent
"Phototaking lens system". It has 2 elements with 3 aspheric surfaces. The focal length is 5.0346 mm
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
| 1 | 8.151 | 1.4179 | 1.5569 / 48.55 | asphere |
| 2 | 2.9678 | 6.5062 | air |  |
| 3 | infinity | 3.2618 | air | stop |
| 4 | 9.866 | 4.0828 | 1.51633 / 64.15 |  |
| 5 | -5.5846 | 2.2915 | air | asphere |
| 6 | 91210 | 0 | 1001 / -3.45 | diffractive surface, as a layer of very high index, asphere |
| 7 | infinity | 2 | 1.52542 / 55.78 | plate that carries the diffractive surface |
| 8 | infinity | 1 | air |  |
| 9 | infinity | 1.6 | 1.51633 / 64.15 | filter or cover plate |
| 10 | infinity | 2.02 | 1.51633 / 64.15 | filter or cover plate |
| 11 | infinity | 1.6 | air |  |
| 12 | infinity | 0.75 | 1.48749 / 70.21 | filter or cover plate |
| 13 | infinity | 1.1694 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.7876E-04 | 2.4553E-05 | -9.2259E-07 | 7.2604E-08 |
| 5 | 0 | 1.8902E-03 | -4.3467E-06 | -1.4919E-06 | 8.8576E-08 |
| 6 | 0 | 4.2564E-07 | -3.1464E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.0346 | mm | 0.0201 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 1.1694 | mm | 0.03 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two misprints corrected: radius 5 is printed 5.5846 without the minus sign (with it the focal
  length is 5.0347, printed 5.0346), and A8 of surface 1 is printed "-9.2259 x 10^7", read as 10^-7.
- The table prints the index 1000 for the diffractive layer, the text 1001. With 1001 the printed
  focal length, image distance and power of the diffractive surface come out, so 1001 is given.
- The aspheric terms of the diffractive layer set the spacing of its lines.
- The text prints no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
