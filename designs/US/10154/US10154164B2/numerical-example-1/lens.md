# Document scanner lens with a curved mirror, 12 elements, 13.59 mm, f/8

- lens: US10154164B2/numerical-example-1
- source: US10154164B2
- example: Numerical Example 1, in text.md
- type: document scanner lens
- elements: 13
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 13.59
- f_number: 8
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a camera scanner by Canon from the patent "Imaging optical system and reading apparatus
including the same". The light from the page meets a concave aspheric mirror first, forms an image
in front of it and is imaged again by 12 lens elements onto a large sensor. This keeps the scanner
low. The focal length is 13.59 mm at f/8, the picture reaches 28.81 mm from the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 390 from surface 1.
- Stop: surface 15.
- F-number 8 (on the side of the image).
- Field: image heights up to 28.81. The lens is used off the axis, since the lenses stand in front
  of the mirror.
- Image: surface 25, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -88.37 | -173.97 | mirror |  |
| 2 | even asphere | 79.5 | -2.5 | 1.583 / 59.38 |  |
| 3 | even asphere | infinity | -0.7 | air |  |
| 4 | sphere | -36.42 | -7 | 1.654 / 39.70 |  |
| 5 | sphere | -103.24 | -4.4 | air |  |
| 6 | sphere | 97.81 | -4.04 | 1.762 / 40.10 |  |
| 7 | sphere | -71.47 | -4.81 | air |  |
| 8 | sphere | 110.99 | -7.03 | 1.729 / 54.68 |  |
| 9 | sphere | 46.83 | -3.05 | air |  |
| 10 | sphere | -91.75 | -6.18 | 1.595 / 67.74 |  |
| 11 | sphere | 94.26 | -3.64 | 1.702 / 41.24 |  |
| 12 | sphere | -514.74 | -6.04 | air |  |
| 13 | sphere | -27.97 | -5.26 | 1.595 / 67.74 |  |
| 14 | sphere | 135.24 | -2.68 | air |  |
| 15 | sphere | infinity | -6 | air | stop |
| 16 | sphere | 25.42 | -2.04 | 1.883 / 40.76 |  |
| 17 | sphere | -360.05 | -6.63 | 1.595 / 67.74 |  |
| 18 | sphere | 27.81 | -2 | air |  |
| 19 | sphere | 51.9 | -3.41 | 1.816 / 46.62 |  |
| 20 | sphere | 607.15 | -2.08 | air |  |
| 21 | even asphere | 182.25 | -5.22 | 1.583 / 59.38 |  |
| 22 | sphere | 39.06 | -0.7 | air |  |
| 23 | sphere | -62.74 | -8.5 | 1.497 / 81.54 |  |
| 24 | sphere | 123.57 | -35.99 | air |  |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.925 | 6.1E-08 | -8.82E-12 | 4.41E-16 | -1.37E-20 | 0 |
| 2 | -1.24 | -8.93E-07 | 2.18E-09 | -8.36E-12 | 3.11E-15 | 9.36E-19 |
| 3 | 0 | 1.39E-07 | 7.3E-10 | -8.53E-12 | 1.63E-15 | 0 |
| 21 | -0.529 | 2.65E-06 | 1.61E-08 | -3.69E-11 | 9.43E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 13.59 | mm | 0.0544 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table lists the surfaces with the light running from the mirror to the sensor as the positive
  direction. Here the light first runs to the mirror along +z, so all radii, distances and aspheric
  terms have the other sign.
- The last thickness is the printed total distance TD (303.87 mm, mirror to image) minus the sum of
  the other distances.
- The patent does not print the distance of the page. Traced back from the sensor through the stop,
  the light of all image heights from 2 mm up comes together 373 to 405 mm in front of the mirror,
  so 390 mm is used here. No expected value depends on it.
- The patent prints an angle omega of 16 degrees. It does not say between which rays, and it is not
  used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
