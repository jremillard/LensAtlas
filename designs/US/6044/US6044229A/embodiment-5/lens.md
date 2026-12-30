# Zoom viewfinder with a real picture, angular magnification 0.43 to 1.00

- lens: US6044229A/embodiment-5
- source: US6044229A
- example: Fifth embodiment, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 26.4 to 10.6
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus for a compact camera with a zoom lens. The objective makes a small picture
inside the camera, two prisms turn it upright and the eyepiece shows it to the eye. The prisms are
listed as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 13.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.43 | 26.4 | 6.819 | 3 | 2.781 |
| 2 | 0.63 | 17.4 | 3.533 | 3.5 | 5.49 |
| 3 | 1 | 10.6 | 1.062 | 0.8 | 10.354 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14 | 0.7 | 1.58423 / 30.49 |  |
| 2 | 8.309 | d2 | air | asphere |
| 3 | 7.378 | 1.5 | 1.49241 / 57.66 | asphere |
| 4 | -29.755 | d4 | air |  |
| 5 | 13.803 | 1.2 | 1.49241 / 57.66 | asphere |
| 6 | -14.497 | d6 | air | asphere |
| 7 | -20.244 | 13 | 1.52542 / 55.78 | asphere |
| 8 | infinity | 1.5 | air |  |
| 9 | 12.5 | 26.5 | 1.52542 / 55.78 |  |
| 10 | -100 | 1.5 | air |  |
| 11 | 14.759 | 4.75 | 1.52542 / 55.78 | asphere |
| 12 | -44.792 | 18.5 | air |  |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -3.67985 | 3.7971E-04 | 3.74134E-05 | -4.16775E-06 | -1.63079E-07 |
| 3 | -1.23269 | -3.2729E-04 | 5.88174E-05 | -7.24989E-06 | 2.71574E-07 |
| 5 | -15.94329 | 6.82217E-05 | -1.33147E-05 | 2.5522E-06 | 1.48482E-08 |
| 6 | 7.90302 | -2.9101E-04 | 5.8632E-05 | -1.22821E-06 | 7.75258E-08 |
| 7 | 9.12799 | -7.80112E-04 | 4.14229E-05 | -1.62797E-06 | 0 |
| 11 | 0.89931 | -1.84732E-04 | 6.20229E-06 | -2.57344E-07 | 3.79816E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.43 |  | 0.0108 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.63 |  | 0.0158 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1 |  | 0.025 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. 3000 mm is taken, the usual one; with it the light leaves with
  -0.5, -0.7, -0.5 dioptres in the three zoom positions.
- r_5 is printed as -13.803. With that no zoom position forms a picture near the field frame. With
  +13.803 all three positions leave the eyepiece with about -0.6 dioptres and with the printed
  magnifications, so the minus sign is a misprint.
- A_10 of surface 11 is printed as 3.79816, with "x 10^-9" cut off to the end of the table.
- The table is for the standard field frame between the prisms. The narrower frames for other
  picture shapes are flat stops in front of it.
- The table was read by an AI from the text of the patent and traced before it was taken.
