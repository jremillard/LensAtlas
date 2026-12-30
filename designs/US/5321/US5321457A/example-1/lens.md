# Viewfinder with relay lens for normal and panorama pictures

- lens: US5321457A/example-1
- source: US5321457A
- example: Example 1 in text.md
- type: viewfinder
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd.: the eye looks through it. The patent's title is "Real
image type finder system that changes an aspect ratio of a visual field by varying magnification".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 25.
- Aperture: 2 mm diameter at the stop. The patent does not print it.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye. Its
  distance of 15 mm is assumed.

| position | d11 | d21 |
|---|---|---|
| 1 | 32.886 | 3.602 |
| 2 | 3 | 33.488 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -72.0016 | 1 | 1.58362 / 30.37 |  |
| 2 | 16.4843 | 20.788 | air | asphere |
| 3 | 6.0215 | 3.3 | 1.4926 / 58.02 | asphere |
| 4 | 325.4231 | 0.3 | air |  |
| 5 | 16.5366 | 1.505 | 1.58362 / 30.37 |  |
| 6 | 5.6908 | 1.7 | air |  |
| 7 | 9.3402 | 1.907 | 1.4926 / 58.02 | asphere |
| 8 | 69.352 | 0.5 | air |  |
| 9 | 21.076 | 14.5 | 1.4926 / 58.02 |  |
| 10 | -12.7613 | 1.5 | air |  |
| 11 | infinity | d11 | air |  |
| 12 | 9.9812 | 3.147 | 1.4926 / 58.02 | asphere |
| 13 | 59.4411 | 0.55 | air |  |
| 14 | 4.5 | 4.05 | 1.4926 / 58.02 |  |
| 15 | -15.9185 | 0.91 | air |  |
| 16 | -5.7959 | 1.7315 | 1.80518 / 25.43 |  |
| 17 | 2.6705 | 1.008 | air |  |
| 18 | 8.6701 | 5.026 | 1.4926 / 58.02 |  |
| 19 | -4.4586 | 13.879 | air |  |
| 20 | 9.7314 | 3.283 | 1.4926 / 58.02 |  |
| 21 | 99.8328 | d21 | air |  |
| 22 | infinity | 17.13 | air |  |
| 23 | 70.2848 | 2.9 | 1.4926 / 58.02 |  |
| 24 | -10.6502 | 15 | air |  |
| 25 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.7175E-04 | -1.8264E-06 | 6.3268E-08 |
| 3 | 0 | -5.0189E-04 | -5.8085E-07 | -3.8715E-07 |
| 7 | 0 | -2.5756E-04 | -4.568E-06 | 2.4932E-07 |
| 12 | 0 | -1.1658E-04 | -6.5054E-06 | -1.2812E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | distance of the second intermediate image from surface 21 | position 1, surfaces 12 to 21 with the object on surface 11 | 3.602 | mm | 0.02 | printed | Example 1 in text.md: the text calls surface 11 the first and surface 22 the second image surface |
| image_2 | distance of the second intermediate image from surface 21 | position 2, surfaces 12 to 21 with the object on surface 11 | 33.488 | mm | 0.02 | printed | Example 1 in text.md: the text calls surface 11 the first and surface 22 the second image surface |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.48 to -0.45 dioptres (1/m; negative: as from an object
  in front of the eye) at the 2 positions. One wrong radius would change that by much more, so it
  checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 1.39 dioptres of that.
- The distance of the object is not printed. 3000 mm is taken because the light then leaves with
  nearly the same convergence at both positions.
- Position 1 is for the normal picture size, position 2 for panorama. The relay lens moves and
  enlarges the picture two times.
- The patent prints no magnification. Calculated: 0.310 and 0.617.
- The table was read by an AI from the text of the patent and traced before it was taken.
