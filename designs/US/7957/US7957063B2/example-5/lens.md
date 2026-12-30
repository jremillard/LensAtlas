# Tele converter in front of a 23 mm camera lens, 16 elements, 69 mm, diffractive

- lens: US7957063B2/example-5
- source: US7957063B2
- example: Example 5, table 5, in text.md
- type: camera lens with converter
- elements: 17
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A tele converter by Nikon in front of a small camera lens, from a patent on diffractive optical
devices. The converter (surfaces 1 to 10) makes the focal length of the camera lens 2.9 times
longer. Grooves between two layers of resin correct its color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 19.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.73103 | 2.1 | 1.84666 / 23.8 | element 1 |
| 2 | 51.921 | 8.8 | 1.59087 / 62.3 | element 2 |
| 3 | 800 | 0.2 | 1.55389 / 38.1 | diffractive |
| 4 | 799.58517 | 0.5 | air |  |
| 5 | 29.81173 | 8.7 | 1.51680 / 64.1 | element 4 |
| 6 | 57.75832 | 34.95 | air |  |
| 7 | -38.44319 | 2.9 | 1.67270 / 32.1 | element 5 |
| 8 | -16.828 | 1.2 | 1.83481 / 42.7 | element 6 |
| 9 | 12.6118 | 3.2 | 1.69895 / 30.1 | element 7 |
| 10 | 339.72108 | 3.2 | air |  |
| 11 | infinity | 1 | 1.51680 / 64.1 | protective glass |
| 12 | infinity | 3.04 | air |  |
| 13 | 24.48279 | 1.3 | 1.80400 / 46.6 | element 9 |
| 14 | 9.03807 | 2.75 | air |  |
| 15 | -64.22243 | 1.1 | 1.62041 / 60.3 | element 10 |
| 16 | 16.64281 | 0.6 | air |  |
| 17 | 13.25307 | 2.5 | 1.84666 / 23.8 | element 11 |
| 18 | 31.08525 | 2.3 | air |  |
| 19 | infinity | 1.72 | air | stop |
| 20 | 26.7495 | 2.1 | 1.80400 / 46.6 | element 12 |
| 21 | -53.9573 | 0.2 | air |  |
| 22 | 10.8137 | 3.9 | 1.63930 / 44.9 | element 13 |
| 23 | -17.365 | 4 | 1.78470 / 26.3 | element 14 |
| 24 | 8.2666 | 0.85 | air |  |
| 25 | 42.6293 | 2.1 | 1.48749 / 70.2 | element 15 |
| 26 | -42.6293 | 4.5 | air |  |
| 27 | 17.4452 | 2.2 | 1.80440 / 39.6 | element 16 |
| 28 | 43.1351 | 20.54 | air |  |
| 29 | 132.1518 | 2.5 | 1.60602 / 57.4 | element 17 |
| 30 | -36.47286 | 1 | air | asphere |
| 31 | infinity | 0.5 | 1.51680 / 64.1 | filter |
| 32 | infinity | 4.63 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 30 | 0 | 1.7718E-04 | 1.1671E-06 | -3.7998E-08 | 4.248E-10 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 3 | -3.9898E-05 | -3.0119E-08 | 6.9671E-12 | -8.4499E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 4.63 | mm | 0.05 | printed | table 5 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the grooves as a layer without thickness and with the index 10001. Here they are
  one diffractive surface. The path added is 10000 times the difference of the shapes of the two
  faces of that layer. So surfaces 4 to 33 of the patent are surfaces 3 to 32 here.
- Focal length, F-number and field stand only in a drawing. The calculated focal length is 68.69 mm,
  that of the camera lens alone 23.38 mm. At f/4 the lens is sharp to 0.02 mm over a half field of
  4.5 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
