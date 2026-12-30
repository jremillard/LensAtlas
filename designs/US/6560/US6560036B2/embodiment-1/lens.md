# Zoom viewfinder, 0.4 to 1.58 times

- lens: US6560036B2/embodiment-1
- source: US6560036B2
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 25.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image type view finder". It has
6 elements and 6 aspheric surfaces and shows the scene 0.4 to 1.58 times as large as the bare eye
sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 16.
- Aperture: 5 mm diameter at the stop.
- Half field: 25.3 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 25.3 | 0.73 | 2.9 | 8.9 |
| 2 | not given | 4.443 | 1.8103 | 6.2767 |
| 3 | 6.1 | 6.4 | 5.03 | 1.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.5249 | 3.05 | 1.52542 / 55.78 | element 1 |
| 2 | -15.2884 | d2 | air | asphere |
| 3 | -13.8221 | 0.8 | 1.58423 / 30.49 | element 2 |
| 4 | 10.4061 | d4 | air | asphere |
| 5 | -6.3215 | 0.8 | 1.49235 / 57.86 | element 3, asphere |
| 6 | 49.1476 | d6 | air |  |
| 7 | 9.8371 | 3 | 1.52542 / 55.78 | element 4, asphere |
| 8 | -8.3996 | 0.3 | air | asphere |
| 9 | infinity | 19.8095 | 1.52542 / 55.78 | plate or prism, drawn straight |
| 10 | infinity | 3.0655 | air |  |
| 11 | infinity | 0 | air |  |
| 12 | 20.8562 | 29.35 | 1.52542 / 55.78 | element 5 |
| 13 | infinity | 1.2 | air |  |
| 14 | 13.8789 | 2.1 | 1.49235 / 57.86 | element 6, asphere |
| 15 | -40.423 | 16.5 | air |  |
| 16 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -5.6133 | 8.0814E-05 | 7.7162E-07 | -7.4732E-08 | 1.2054E-09 |
| 4 | -1.6293 | -1.8982E-03 | 6.2729E-05 | -1.795E-06 | -1.7119E-07 |
| 5 | 0.3589 | -2.3472E-04 | -1.0714E-04 | 1.41914E-05 | -7.5033E-07 |
| 7 | 0.0836 | 2.8776E-05 | -3.8782E-05 | 1.5111E-06 | -3.3333E-09 |
| 8 | -1.158 | 5.4874E-04 | -3.1641E-05 | 9.9541E-07 | -1.9887E-09 |
| 14 | -1.381 | -2.0827E-04 | 5.3546E-06 | -2.6643E-07 | 3.4809E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.4 |  | 0.006 | printed | Embodiment 1 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.58 |  | 0.0158 | printed | Embodiment 1 in text.md |
| f1 | focal length | surfaces 1 to 2 | 15.6304 | mm | 0.0625 | printed | printed with the table in text.md |
| f2 | focal length | surfaces 3 to 4 | -10.0392 | mm | 0.0402 | printed | printed with the table in text.md |
| f3 | focal length | surfaces 5 to 6 | -11.3223 | mm | 0.0453 | printed | printed with the table in text.md |
| f4 | focal length | surfaces 7 to 8 | 9.1412 | mm | 0.0366 | printed | printed with the table in text.md |
| fe | focal length | surfaces 9 to 15 | 21.02 | mm | 0.0841 | printed | printed with the table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.397, 0.767, 1.584 in the positions 1 to 3;
  the light reaches the eye with -1.00 to -0.02 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -1.02, -1.20, -0.85 diopters.
- The patent calls the first group f_1 (surfaces 1 and 2), and so on. The printed focal lengths of
  all four groups and of the eyepiece (fe, 21.02) follow from the table to 4 or 5 digits.
- The first line of the aspheric terms says "3rd surface". The terms belong to surface 2: the lens
  table marks surface 2 as aspheric and not surface 3, and in the other embodiments it is surface 2.
- The object distance is not printed. 3000 mm is taken, as for the other examples of this patent,
  because the light then leaves with nearly the same convergence at all magnifications.
- The table was read by an AI from the text of the patent and traced before it was taken.
