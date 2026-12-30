# Inverted Galilean zoom finder, table 3, magnification 0.38 to 0.6257

- lens: US5745302A/table-3
- source: US5745302A
- example: Table III, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder for compact cameras by Fuji, from the patent "Inverted Galilean type zoom finder
lens system". It has only three single plastic lenses: a positive and a negative one, which move,
and an eyepiece shaped like a thick shell. The picture is upright without a prism.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7, the pupil of the eye.
- Aperture: not given. No expected value depends on it. Use a pupil of 2 mm at the eye for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | 0.38 | 0.6 | 10.63 |
| 2 | 0.4948 | 2.8 | 8.43 |
| 3 | 0.6257 | 4.57 | 6.66 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.657 | 5.7 | 1.49023 / 57.6 | element 1 |
| 2 | -40.177 | d2 | air |  |
| 3 | -29.162 | 1.8 | 1.49023 / 57.6 | element 2 |
| 4 | 4.352 | d4 | air |  |
| 5 | -5.314 | 8.98 | 1.49023 / 57.6 | element 3 |
| 6 | -6.68 | 14.5 | air |  |
| 7 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.0314 | -1.104900E-04 | 2.770500E-07 | -2.084000E-09 | 1.300000E-13 |
| 4 | -1.5484 | -1.574900E-04 | 4.199900E-05 | -9.692800E-07 | 5.896500E-19 |
| 6 | -0.1358 | 3.070300E-04 | -3.904100E-06 | 6.124000E-08 | 3.814200E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.38 |  | 0.026 | printed | text, data of the example |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.4948 |  | 0.026 | printed | text, data of the example |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.6257 |  | 0.026 | printed | text, data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed magnifications are a little larger than those for a far object (0.374, 0.483 and
  0.611 from the table). For an object at 3 m, compared with the naked eye at the same place, the
  table gives the printed values within 1.5 percent.
- The conic constants of the patent are 1 for a sphere: with them one less, the light at the edge
  of the eye pupil converges like the middle. The terms a_2 to a_5 belong to the 4th to 10th power
  of the height.
- The paraxial curvatures printed below the table agree with the radii.
- The table was read by an AI from the text of the patent and traced before it was taken.
