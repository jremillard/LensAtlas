# Zoom viewfinder with a real picture for a 38 to 76 mm camera, FIG. 1

- lens: US5640632A/figure-1
- source: US5640632A
- example: Numerical example of FIG. 1, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 25 to 13.75
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon for a compact camera with a 38 to 76 mm zoom lens. The objective makes a small
picture inside the camera, two thick prisms turn it upright and the eyepiece shows it to the eye.
The prisms are listed as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 11.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 |
|---|---|---|---|
| 1 | 25 | 8.15 | 2.3 |
| 2 | not given | 3.96 | 5.62 |
| 3 | 13.75 | 1.56 | 8.94 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.61 | 1.29 | 1.58306 / 30.2 |  |
| 2 | 29.67 | d2 | air |  |
| 3 | 11.15 | 3.09 | 1.49171 / 57.4 |  |
| 4 | -10.75 | d4 | air | asphere |
| 5 | 12.38 | 14.15 | 1.57090 / 33.8 |  |
| 6 | infinity | 0.63 | air |  |
| 7 | infinity | 24 | 1.57090 / 33.8 |  |
| 8 | infinity | 0.2 | air |  |
| 9 | 21.82 | 3.2 | 1.49171 / 57.4 | asphere |
| 10 | -13.08 | 14 | air |  |
| 11 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 4.11E-04 | -7.4E-06 | 5.97E-07 |
| 9 | 0 | -1.41E-04 | 1.17E-06 | -1.7E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| pupil_distance | distance of the pupil of the eye behind the last lens surface |  | 14 | mm | 0.056 | printed | lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. 3000 mm is taken: with it the light leaves with the same -0.8
  dioptres in all three zoom positions, which also proves the table.
- The angular magnification is not printed. The table gives 0.428, 0.587, 0.747.
- Half field: printed only for both ends.
- The table was read by an AI from the text of the patent and traced before it was taken.
