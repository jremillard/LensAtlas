# Zoom viewfinder, angular magnification 0.46 to 1.2

- lens: US5434636A/example-4
- source: US5434636A
- example: Example 4 in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Asahi Kogaku Kogyo Kabushiki Kaisha: the eye looks through it and sees the
scene 0.46 to 1.2 times as large as without it. The patent's title is "Real image type view finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 19.
- Aperture: 3 mm diameter at the stop. The patent does not print it.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 0.46 | 24 | 3.2 | 17.86 | 13.99 |
| 2 | 1.2 | 8.8 | 2.96 | 1.05 | 31.04 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.83 | 1.49176 / 57.4 |  |
| 2 | infinity | d2 | air |  |
| 3 | -22.14 | 1 | 1.58547 / 29.9 | asphere |
| 4 | 45.798 | d4 | air | asphere |
| 5 | 14.083 | 2.53 | 1.49176 / 57.4 | asphere |
| 6 | -7.406 | 0.1 | air |  |
| 7 | -7.343 | 1.14 | 1.58547 / 29.9 |  |
| 8 | -15.248 | d8 | air | asphere |
| 9 | 11.562 | 3 | 1.49176 / 57.4 |  |
| 10 | -52.376 | 3.73 | air |  |
| 11 | 59.216 | 3.03 | 1.49176 / 57.4 | asphere |
| 12 | infinity | 4.27 | air |  |
| 13 | infinity | 20.76 | 1.49176 / 57.4 |  |
| 14 | infinity | 1.4 | air |  |
| 15 | 22.192 | 2.28 | 1.49176 / 57.4 |  |
| 16 | -18.452 | 1.4 | air |  |
| 17 | infinity | 1.4 | 1.49176 / 57.4 |  |
| 18 | infinity | 12.7 | air |  |
| 19 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 4.7832E-05 | 1.5486E-05 | 5.5221E-07 |
| 4 | 0 | -1.1519E-04 | 3.3296E-05 | -1.2681E-06 |
| 5 | 0 | -1.7325E-04 | 2.6977E-05 | -9.9998E-07 |
| 8 | 0 | 8.5086E-05 | 3.8492E-06 | 0 |
| 11 | 0 | -1.1121E-03 | 1.6258E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.46 |  | 0.012 | printed | tables 4 and 12 |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 1.2 |  | 0.012 | printed | tables 4 and 12 |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -1.01 | 1/m | 0.1 | printed | tables 4 and 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.01 dioptres (1/m; negative: as from an object in front
  of the eye) at the 2 positions. One wrong radius would change that by much more, so it checks the
  whole table.
- Real rays through a pupil of 3 mm diameter leave within 0.44 dioptres of that.
- Table 12 gives "diopter (3 m)", so the object is 3 m away.
- The printed diameter of the pupil of the eye is 3.0 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
