# Viewfinder for a compact camera, 5 parts, magnification 0.27

- lens: US6052541A/example-5
- source: US6052541A
- example: Numerical Example 5 in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon Kabushiki Kaisha from the patent "Viewfinder optical system and photographing
apparatus having the same". It has 3 elements and 5 aspheric surfaces. The magnification is 0.27,
calculated from the focal lengths of the objective and the eyepiece.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 1 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.74 | 1.5 | 1.4917 / 57.4 | element 1, asphere |
| 2 | 7.037 | 4.02 | air | asphere |
| 3 | infinity | 4 | air | stop |
| 4 | 13.19 | 3.5 | 1.49171 / 57.4 | element 2, asphere |
| 5 | -4.309 | 1.5 | air | asphere |
| 6 | infinity | 14 | 1.5709 / 33.8 | prism |
| 7 | -18 | 2 | air |  |
| 8 | infinity | 25 | 1.5709 / 33.8 | prism |
| 9 | infinity | 0.2 | air |  |
| 10 | 27.63 | 2.5 | 1.49171 / 57.4 | element 3, asphere |
| 11 | -14.37 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.777E-03 | -2.266E-04 | 0 |
| 2 | 0 | 5.356E-03 | -4.178E-04 | 0 |
| 4 | 0 | -9.205E-04 | 2.315E-05 | 0 |
| 5 | 0 | 2.03E-03 | -4.067E-05 | 7.186E-06 |
| 10 | 0 | -9.653E-05 | -9.117E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 278.8 | mm | 5.6 | printed | Numerical Example 5 in text.md |
| f2_over_f1 | focal length of surfaces 4 and 5 divided by that of surfaces 1 and 2 |  | -0.75 |  | 0.01 | printed | Table 1 in text.md |
| D_over_f1 | air space between the two front lenses (spaces 2 and 3) divided by the focal length of surfaces 1 and 2 |  | -0.85 |  | 0.01 | printed | Table 1 in text.md |
| fe_over_R7 | focal length of the eyepiece divided by radius 7 |  | -1.09 |  | 0.01 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Viewfinder of a compact camera: objective (surfaces 1, 2, 4, 5), first prism with a curved rear
  face (6, 7), second prism (8, 9), eyepiece (10, 11). The first picture lies on surface 7, as the
  patent says; the calculation puts it within 0.003 mm of that surface.
- The light leaves the finder with -0.98 diopters. The focal length of such a nearly afocal system
  is very sensitive: 0.01 mm more space changes it by about 1 %. So it follows only within 2 %
  (280.0 mm, printed 278.8 mm).
- The radii of the aspheric surfaces are taken from the table of coefficients, which prints one more
  digit.
- The table was read by an AI from the text of the patent and traced before it was taken.
