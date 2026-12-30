# Wide-angle lens with a diffractive surface, 3 elements, 5.0641 mm, f/2.8

- lens: US5978158A/example-5
- source: US5978158A
- example: Example 5, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.0641
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens with a diffractive surface by Olympus Optical Co., Ltd. from the patent
"Phototaking lens system". It has 3 elements with 3 aspheric surfaces. The focal length is 5.0641 mm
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
| 1 | 8.5281 | 1.4618 | 1.49241 / 57.66 | asphere |
| 2 | 3.1543 | 7.0181 | air |  |
| 3 | infinity | 1.2414 | air | stop |
| 4 | 22.9365 | 3.4949 | 1.49241 / 57.66 |  |
| 5 | -5.821 | 1.3572 | air | asphere |
| 6 | 10.4847 | 3.3788 | 1.49241 / 57.66 |  |
| 7 | infinity | 0 | 1001 / -3.45 | diffractive surface, as a layer of very high index |
| 8 | -65590 | 1.1393 | air | asphere |
| 9 | infinity | 1.6 | 1.51633 / 64.15 | filter or cover plate |
| 10 | infinity | 2.02 | 1.51633 / 64.15 | filter or cover plate |
| 11 | infinity | 1.6 | air |  |
| 12 | infinity | 0.75 | 1.48749 / 70.21 | filter or cover plate |
| 13 | infinity | 0.7991 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.2526E-04 | 1.6151E-05 | -5.0518E-07 | 2.5832E-08 |
| 5 | 0 | 7.7318E-04 | -7.6264E-07 | -4.8296E-06 | 4.854E-07 |
| 8 | 0 | -4.8301E-08 | 9.6326E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.0641 | mm | 0.0203 | printed | Example 5 in text.md |
| bf | paraxial focus from the last surface |  | 0.7991 | mm | 0.03 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A8 of surface 1 is printed 5.0518E-07 without a minus sign. With the minus
  sign, as in examples 3, 4, 8 and 9 to 13, the blur over the field up to 30 degrees is about ten
  times smaller (rms 0.002 mm instead of 0.018).
- The table prints the index 1000 for the diffractive layer, the text 1001. With 1001 the printed
  focal length, image distance and power of the diffractive surface come out, so 1001 is given.
- The aspheric terms of the diffractive layer set the spacing of its lines.
- The text prints no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
