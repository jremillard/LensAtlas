# Inverted Galilean zoom finder, table 1, magnification 0.38 to 0.643

- lens: US5745302A/table-1
- source: US5745302A
- example: Table I, in text.md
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
| 1 | 0.38 | 0.6 | 10.7 |
| 2 | 0.488 | 2.8 | 8.5 |
| 3 | 0.643 | 5 | 6.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.763 | 5 | 1.49023 / 57.6 | element 1 |
| 2 | -53.288 | d2 | air |  |
| 3 | -45.959 | 1.8 | 1.49023 / 57.6 | element 2 |
| 4 | 4.045 | d4 | air |  |
| 5 | -4.185 | 6.5 | 1.49023 / 57.6 | element 3 |
| 6 | -5.226 | 14.5 | air |  |
| 7 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.0664 | -1.058600E-04 | 2.598300E-07 | -1.862700E-09 | 1.300000E-13 |
| 4 | -1.3319 | 9.762900E-05 | 4.755800E-05 | -9.750100E-07 | 0 |
| 6 | -0.2553 | 3.251500E-04 | -4.163100E-07 | 1.192100E-07 | 4.546200E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.38 |  | 0.026 | printed | text, data of the example |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.488 |  | 0.026 | printed | text, data of the example |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.643 |  | 0.026 | printed | text, data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed magnifications are a little larger than those for a far object (0.375, 0.474 and
  0.618 from the table). For an object at 3 m, compared with the naked eye at the same place, the
  table gives the printed values within 1.5 percent.
- The conic constants of the patent are 1 for a sphere: with them one less, the light at the edge
  of the eye pupil converges like the middle. The terms a_2 to a_5 belong to the 4th to 10th power
  of the height.
- The paraxial curvatures printed below the table agree with the radii.
- Table IV gives the framing-mark system of the same finder; it is in the folder table-4.
- The table was read by an AI from the text of the patent and traced before it was taken.
