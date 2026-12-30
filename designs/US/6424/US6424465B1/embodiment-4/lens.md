# Converter lens, 15 elements, 90.88 mm

- lens: US6424465B1/embodiment-4
- source: US6424465B1
- example: Embodiment 4 in text.md
- type: converter lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90.88
- wavelength_um: 0.5876
- reading: AI

## Description

A front tele-converter by Nikon with the lens of a compact camera behind it, from the patent "Front
tele-converter, and front tele-converter having vibration-reduction function". Surfaces 1 to 9 are
the converter; its rear group moves sideways against vibrations. The camera lens alone has a focal
length of 23.38 mm; with the converter it is 90.88 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.95778 | 3 | 1.80518 / 25.43 | element 1 |
| 2 | 70.71094 | 12 | 1.497 / 81.61 | element 2 |
| 3 | 1593.6451 | 0.3 | air |  |
| 4 | 56.75897 | 10 | 1.497 / 81.61 | element 3 |
| 5 | 139.20762 | 69.69804 | air |  |
| 6 | -123.13799 | 2.5 | 1.68893 / 31.07 | element 4 |
| 7 | -34.91135 | 1.5 | 1.83481 / 42.72 | element 5 |
| 8 | 13.40252 | 3.2 | 1.72151 / 29.23 | element 6 |
| 9 | 46.80575 | 3.45156 | air |  |
| 10 | infinity | 1 | 1.5168 / 64.1 | plate |
| 11 | infinity | 2.78682 | air |  |
| 12 | 24.48279 | 1.3 | 1.804 / 46.58 | element 7 |
| 13 | 9.03807 | 2.75 | air |  |
| 14 | -64.22243 | 1.1 | 1.62041 / 60.29 | element 8 |
| 15 | 16.64281 | 0.6 | air |  |
| 16 | 13.25307 | 2.5 | 1.84666 / 23.78 | element 9 |
| 17 | 31.08525 | 3.01286 | air |  |
| 18 | infinity | 1 | air | stop |
| 19 | 25.87268 | 2.2 | 1.804 / 46.58 | element 10 |
| 20 | -53.10268 | 0.2 | air |  |
| 21 | 10.85583 | 3.9 | 1.6393 / 44.89 | element 11 |
| 22 | -16.3258 | 4 | 1.7847 / 26.3 | element 12 |
| 23 | 8.29724 | 0.9 | air |  |
| 24 | 104.53267 | 1.95 | 1.48749 / 70.24 | element 13 |
| 25 | -30.45893 | 4.45 | air |  |
| 26 | 16.98763 | 2.25 | 1.8044 / 39.59 | element 14 |
| 27 | 41.3698 | 20.53954 | air |  |
| 28 | 132.1518 | 2.5 | 1.60602 / 57.44 | element 15 |
| 29 | -36.47286 | 1 | air | asphere |
| 30 | infinity | 2.59 | 1.5168 / 64.1 | filter |
| 31 | infinity | 1.5 | air |  |
| 32 | infinity | 0.75 | 1.5168 / 64.1 | filter |
| 33 | infinity | 1.41108 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 29 | 0 | 1.6106E-04 | 1.1671E-06 | -3.7998E-08 | 4.248E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.88 | mm | 0.364 | printed | Embodiment 4 in text.md |
| bf | paraxial focus from the last surface |  | 1.41108 | mm | 0.54528 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the index at the d and at the g line. The Abbe numbers here are those which
  table 1 of the same patent prints for the same glasses.
- Misprints corrected: the radii of surfaces 25 and 29 (printed 30.45893 and 36.47286) have lost
  their minus signs, and so has C8 of surface 29 (printed 3.79980 x 10^-8). The same camera lens
  stands in table 3 with the signs, and the focal length then follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
