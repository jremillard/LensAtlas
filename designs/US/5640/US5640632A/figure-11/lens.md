# Zoom viewfinder with a real picture for a 38 to 76 mm camera, FIG. 11

- lens: US5640632A/figure-11
- source: US5640632A
- example: Numerical example of FIG. 11, in text.md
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
- Stop: surface 12.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | half field (deg) | d2 | d3 | d5 |
|---|---|---|---|---|
| 1 | 25 | 6 | 2.15 | 2.3 |
| 2 | not given | 2.5 | 1.46 | 5.62 |
| 3 | 13.75 | 0.86 | 0.7 | 8.94 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.61 | 1.29 | 1.58306 / 30.2 |  |
| 2 | 29.67 | d2 | air |  |
| 3 | infinity | d3 | air |  |
| 4 | 11.15 | 3.09 | 1.49171 / 57.4 |  |
| 5 | -10.76 | d5 | air | asphere |
| 6 | 12.38 | 14.15 | 1.57090 / 33.8 |  |
| 7 | infinity | 0.63 | air |  |
| 8 | infinity | 24.2 | 1.57090 / 33.8 |  |
| 9 | infinity | 0.2 | air |  |
| 10 | 21.82 | 3.2 | 1.49171 / 57.4 | asphere |
| 11 | -13.08 | 14 | air |  |
| 12 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 4.1E-04 | -7.4E-06 | 5.97E-07 |
| 10 | 0 | -1.41E-04 | 1.17E-06 | -1.7E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| pupil_distance | distance of the pupil of the eye behind the last lens surface |  | 14 | mm | 0.056 | printed | lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. 3000 mm is taken: with it the light leaves with the same -0.4
  dioptres in all three zoom positions, which also proves the table.
- The angular magnification is not printed. The table gives 0.427, 0.587, 0.746.
- Half field: printed only for both ends.
- Stop: surface 3 is the movable stop of the patent. At the wide end it cuts only the edge of the
  light on the axis. The pupil of the eye is taken as the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
