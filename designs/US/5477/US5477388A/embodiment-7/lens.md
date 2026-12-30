# Camera lens, 10 elements, 100 mm, f/2.8

- lens: US5477388A/embodiment-7
- source: US5477388A
- example: Embodiment 7 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon corporation from the patent "Inverse telescopic wide angle lens". It has 10
elements and 1 aspheric surface. The focal length is 100 mm at f/2.8, with a half field of 50
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 8.1965 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 733.445 | 5.464 | 1.77279 / 49.45 | element 1 |
| 2 | 96.873 | 109.289 | air | asphere |
| 3 | 226.711 | 26.719 | 1.77279 / 49.45 | element 2 |
| 4 | 96.883 | 109.289 | 1.59507 / 35.51 | element 3 |
| 5 | 1255.857 | 1.639 | air |  |
| 6 | 123.439 | 43.715 | 1.60342 / 38.03 | element 4 |
| 7 | 245.521 | 16.393 | air |  |
| 8 | 330.203 | 19.672 | 1.57501 / 41.42 | element 5 |
| 9 | -61.987 | 10.928 | 1.7481 / 52.3 | element 6 |
| 10 | -477.301 | 10.928 | air |  |
| 11 | -462.429 | 26.229 | 1.80411 / 46.55 | element 7 |
| 12 | -99.306 | 5.464 | 1.80518 / 25.35 | element 8 |
| 13 | 275.371 | 10.928 | air |  |
| 14 | -249.244 | 14.754 | 1.62041 / 60.14 | element 9 |
| 15 | -104.473 | 1.092 | air |  |
| 16 | 327.801 | 19.13 | 1.62041 / 60.14 | element 10 |
| 17 | -210.719 | 206.01 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 7 in text.md |
| bf | paraxial focus from the last surface |  | 206.01 | mm | 0.05 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Asphere: the text says that surface 2 is a paraboloid (kappa = 0, that is K = -1).
- The printed total length, 637.6 mm from surface 1 to the image, is the sum of all spaces.
- Stop: the text puts the diaphragm between the front and the rear lens group, in the space behind
  surface 7. The lens table does not mark the place;
  the middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
