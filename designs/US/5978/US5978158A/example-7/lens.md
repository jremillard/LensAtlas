# Wide-angle lens with a diffractive surface, 3 elements, 5.0304 mm, f/2.8

- lens: US5978158A/example-7
- source: US5978158A
- example: Example 7, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.0304
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens with a diffractive surface by Olympus Optical Co., Ltd. from the patent
"Phototaking lens system". It has 3 elements with 2 aspheric surfaces. The focal length is 5.0304 mm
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
| 1 | 15.1841 | 2.6305 | 1.84666 / 23.78 |  |
| 2 | 47.3824 | 0.8494 | air |  |
| 3 | 12.2804 | 0.7131 | 1.48749 / 70.21 |  |
| 4 | 2.9021 | 3.4903 | air |  |
| 5 | infinity | 1.4054 | air | stop |
| 6 | infinity | 1.5 | 1.45851 / 66.75 | plate that carries the diffractive surface |
| 7 | 40720 | 0 | 1001 / -3.45 | diffractive surface, as a layer of very high index, asphere |
| 8 | infinity | 0.9958 | air |  |
| 9 | 16.1274 | 3 | 1.762 / 40.1 |  |
| 10 | -5.4552 | 0.25 | air | asphere |
| 11 | infinity | 1.6 | 1.51633 / 64.15 | filter or cover plate |
| 12 | infinity | 2.02 | 1.51633 / 64.15 | filter or cover plate |
| 13 | infinity | 1.6 | air |  |
| 14 | infinity | 0.75 | 1.48749 / 70.21 | filter or cover plate |
| 15 | infinity | 1.57 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -8.205E-07 | 3.599E-08 | 2.7916E-08 | -3.5372E-09 |
| 10 | 0 | 1.0962E-03 | 2.1851E-05 | 1.7086E-06 | -4.4857E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.0304 | mm | 0.0201 | printed | Example 7 in text.md |
| bf | paraxial focus from the last surface |  | 1.57 | mm | 0.03 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two misprints corrected: A4 and A10 of the diffractive layer are printed 8.2050E-07 and
  3.5372E-09, both without a minus sign. With both signs the blur over the field up to 20 degrees is
  twenty times smaller (rms 0.004 mm instead of 0.077), and at 30 degrees 0.016 mm instead of 0.55.
  No other pair of signs comes near.
- The table prints the index 1000 for the diffractive layer, the text 1001. With 1001 the printed
  focal length, image distance and power of the diffractive surface come out, so 1001 is given.
- The aspheric terms of the diffractive layer set the spacing of its lines.
- The text prints no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
