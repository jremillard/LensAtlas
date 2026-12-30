# Zoom viewfinder, angular magnification 0.56 to 1

- lens: US6154314A/embodiment-7
- source: US6154314A
- example: Embodiment 7, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.56 to 1 times as large as without
it. The patent's title is "Real image mode variable magnification finder". Prisms are listed as
plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 14.
- Aperture: 5 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 |
|---|---|---|---|---|
| 1 | 0.56 | 24.6 | 5.8026 | 0.6 |
| 2 | 0.79 | 16.4 | 2.9326 | 3.3364 |
| 3 | 1 | 12.8 | 1.5453 | 5.7745 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.8954 | 1 | 1.58423 / 30.49 |  |
| 2 | 16.161 | d2 | air |  |
| 3 | 8.1551 | 4.2737 | 1.52542 / 57.78 | asphere |
| 4 | -6.9596 | d4 | air | asphere |
| 5 | 6.7865 | 1.4674 | 1.58423 / 30.49 | asphere |
| 6 | 5.843 | 0.92 | air | asphere |
| 7 | infinity | 12 | 1.52542 / 55.78 |  |
| 8 | infinity | 1.6179 | air |  |
| 9 | infinity | -0.1 | air |  |
| 10 | 10.373 | 18.5 | 1.52542 / 55.78 |  |
| 11 | infinity | 0.6557 | air |  |
| 12 | 15.131 | 3.0591 | 1.49241 / 57.66 | asphere |
| 13 | -11.9141 | 15.92 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.0298 | -9.8558E-04 | -1.9652E-05 | 1.6763E-06 | -2.2067E-07 |
| 4 | 0.0218 | 2.6191E-04 | -1.7595E-05 | 5.3141E-07 | -7.1628E-08 |
| 5 | -0.0137 | 3.1514E-05 | 5.4653E-06 | 9.4575E-06 | -1.66E-06 |
| 6 | 0.1181 | 2.8536E-05 | 5.0435E-05 | 2.344E-05 | -4.4028E-06 |
| 12 | -2.0058 | -2.1032E-04 | 4.1111E-06 | -8.3856E-08 | 6.3382E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.56 |  | 0.0061 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.79 |  | 0.0032 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1 |  | 0.0054 | printed | head of the table |
| fr | focal length of surfaces 12 to 13 |  | 14.061 | mm | 0.056 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.63 to -0.42 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.28 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The convergence of the light changes more from position to position here than in the other finders
  of the patent. The spaces are as printed.
- The table was read by a program and not by a person.
