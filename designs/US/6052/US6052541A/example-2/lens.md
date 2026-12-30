# Viewfinder for a compact camera, 5 parts, magnification 0.31

- lens: US6052541A/example-2
- source: US6052541A
- example: Numerical Example 2 in text.md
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
apparatus having the same". It has 3 elements and 4 aspheric surfaces. The magnification is 0.31,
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
| 1 | 63.56 | 1.2 | 1.4917 / 57.4 | element 1, asphere |
| 2 | 4.71 | 4.15 | air |  |
| 3 | infinity | 3.8 | air | stop |
| 4 | 13.82 | 3.6 | 1.49171 / 57.4 | element 2, asphere |
| 5 | -4.534 | 1.9 | air | asphere |
| 6 | infinity | 14 | 1.5247 / 56.2 | prism |
| 7 | -21 | 2 | air |  |
| 8 | infinity | 25 | 1.5709 / 33.8 | prism |
| 9 | infinity | 0.2 | air |  |
| 10 | 27.63 | 2.5 | 1.49171 / 57.4 | element 3, asphere |
| 11 | -14.37 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.71E-03 | -4.948E-05 | 0 |
| 4 | 0 | -9.373E-04 | -2.528E-05 | 0 |
| 5 | 0 | 1.728E-03 | -5.426E-05 | 4.031E-06 |
| 10 | 0 | -9.653E-05 | -9.117E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 319.2 | mm | 6.4 | printed | Numerical Example 2 in text.md |
| f2_over_f1 | focal length of surfaces 4 and 5 divided by that of surfaces 1 and 2 |  | -0.71 |  | 0.01 | printed | Table 1 in text.md |
| D_over_f1 | air space between the two front lenses (spaces 2 and 3) divided by the focal length of surfaces 1 and 2 |  | -0.76 |  | 0.01 | printed | Table 1 in text.md |
| fe_over_R7 | focal length of the eyepiece divided by radius 7 |  | -0.93 |  | 0.01 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Viewfinder of a compact camera: objective (surfaces 1, 2, 4, 5), first prism with a curved rear
  face (6, 7), second prism (8, 9), eyepiece (10, 11). The first picture lies on surface 7, as the
  patent says; the calculation puts it within 0.003 mm of that surface.
- The light leaves the finder with -0.99 diopters. The focal length of such a nearly afocal system
  is very sensitive: 0.01 mm more space changes it by about 1 %. So it follows only within 2 %
  (317.4 mm, printed 319.2 mm).
- The radii of the aspheric surfaces are taken from the table of coefficients, which prints one more
  digit.
- The radius in the coefficients of surface 4 is printed as "1.382D + 91"; the lens table has 13.82.
- The table was read by an AI from the text of the patent and traced before it was taken.
