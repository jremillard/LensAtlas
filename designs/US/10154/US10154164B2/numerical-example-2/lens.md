# Document scanner lens with a curved mirror, 14 elements, 16.75 mm, f/10

- lens: US10154164B2/numerical-example-2
- source: US10154164B2
- example: Numerical Example 2, in text.md
- type: document scanner lens
- elements: 15
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 16.75
- f_number: 10
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a camera scanner by Canon from the patent "Imaging optical system and reading apparatus
including the same". The light from the page meets a concave aspheric mirror first, forms an image
in front of it and is imaged again by 14 lens elements onto a large sensor. This keeps the scanner
low. The focal length is 16.75 mm at f/10, the picture reaches 29.17 mm from the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 376 from surface 1.
- Stop: surface 16.
- F-number 10 (on the side of the image).
- Field: image heights up to 29.17. The lens is used off the axis, since the lenses stand in front
  of the mirror.
- Image: surface 28, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -105.95 | -197.28 | mirror |  |
| 2 | even asphere | 102.87 | -1.91 | 1.516 / 64.14 |  |
| 3 | even asphere | -1242.82 | -0.63 | air |  |
| 4 | sphere | -80.2 | -4.64 | 1.847 / 23.78 |  |
| 5 | sphere | -124.87 | -2.66 | air |  |
| 6 | sphere | 108.08 | -1.71 | 1.800 / 29.84 |  |
| 7 | sphere | -108.23 | -3.5 | air |  |
| 8 | sphere | 251.78 | -7.03 | 1.697 / 55.53 |  |
| 9 | sphere | 100.71 | -3.73 | 1.850 / 32.27 |  |
| 10 | sphere | 58.34 | -0.2 | air |  |
| 11 | sphere | -64.84 | -5.94 | 1.595 / 67.74 |  |
| 12 | sphere | 54.78 | -1.8 | 1.670 / 39.30 |  |
| 13 | sphere | -414.68 | -7.85 | air |  |
| 14 | sphere | -30.8 | -6.37 | 1.595 / 67.74 |  |
| 15 | sphere | 149.17 | -2 | air |  |
| 16 | sphere | infinity | -5.96 | air | stop |
| 17 | sphere | 28.77 | -2.54 | 1.651 / 56.16 |  |
| 18 | sphere | 63.2 | -0.77 | air |  |
| 19 | even asphere | 437.33 | -3.77 | 1.516 / 64.14 |  |
| 20 | sphere | 42.27 | -3.04 | air |  |
| 21 | sphere | 32.23 | -1.01 | 1.883 / 40.76 |  |
| 22 | sphere | -104.36 | -6.8 | 1.522 / 59.84 |  |
| 23 | sphere | 114.79 | -0.7 | air |  |
| 24 | even asphere | -257.45 | -4.31 | 1.516 / 64.14 |  |
| 25 | sphere | 101.66 | -0.8 | air |  |
| 26 | sphere | -69.58 | -7.57 | 1.497 / 81.54 |  |
| 27 | sphere | 62.04 | -35.2 | air |  |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.707 | 3.83E-08 | -3.64E-12 | 1.38E-16 | -1.36E-21 |
| 2 | -10 | -1.71E-06 | -7.23E-09 | 7.82E-12 | 8.17E-15 |
| 3 | -2.97 | -7.36E-07 | -9.48E-09 | 4.89E-12 | 2.49E-14 |
| 19 | -0.13 | -1.92E-05 | -3.98E-08 | 1.98E-09 | -1.51E-11 |
| 24 | -5.22 | 1.59E-05 | 1.91E-08 | -5.11E-11 | 1.71E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 16.75 | mm | 0.067 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table lists the surfaces with the light running from the mirror to the sensor as the positive
  direction. Here the light first runs to the mirror along +z, so all radii, distances and aspheric
  terms have the other sign.
- The last thickness is the printed total distance TD (319.72 mm, mirror to image) minus the sum of
  the other distances.
- The patent does not print the distance of the page. Traced back from the sensor through the stop,
  the light of all image heights from 2 mm up comes together 375 to 377 mm in front of the mirror,
  so 376 mm is used here. No expected value depends on it.
- Surface 8: the table prints the radius -221.78, which is a misprint for -251.78. With the printed
  number the light of the different image heights comes from planes between 480 mm and infinity. A
  search over all single digits of the table shows that only -251.78 brings them all into one plane,
  375 to 377 mm in front of the mirror.
- The patent prints an angle omega of 17.55 degrees. It does not say between which rays, and it is
  not used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
