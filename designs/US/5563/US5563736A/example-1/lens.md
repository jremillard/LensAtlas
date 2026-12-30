# Viewfinder, 0.326 times

- lens: US5563736A/example-1
- source: US5563736A
- example: EXAMPLE 1 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Kodak that makes a real picture inside, where masks for different picture shapes can
be put. An objective, a strong field lens, a long prism that turns the picture upright and an eye
lens, all of plastic. Three faces are aspheric. It shows the scene 0.33 times as large as the bare
eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 2.3 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.206 | air | baffle |
| 2 | 11.9311 | 2.998 | 1.492 / 57.4 | element 1 |
| 3 | -6.853172 | 3.478 | air | asphere |
| 4 | 10.354862 | 2.914 | 1.492 / 57.4 | element 2, asphere |
| 5 | -11.9598 | 1.869 | air |  |
| 6 | infinity | 0.318 | air | mask at the picture |
| 7 | infinity | 31.9 | 1.59 / 30.9 | element 3 |
| 8 | -21.67 | 0.5 | air |  |
| 9 | 36.552478 | 1.767 | 1.492 / 57.4 | element 4, asphere |
| 10 | -71.9015 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.890015 | -1.82554E-04 | 1.41572E-05 | 1.52604E-06 | -6.88382E-08 |
| 4 | 2.466914 | -1.24755E-03 | -1.755E-05 | -1.59344E-07 | 6.08864E-09 |
| 9 | 0 | -2.22186E-05 | 4.02699E-06 | -1.43898E-07 | -8.45662E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.326 |  | 0.006 | printed | EXAMPLE 1 in text.md |
| f_I | focal length of the objective | D line | 9.306 | mm | 0.093 | printed | below the table of EXAMPLE 1 |
| f_II | focal length of the field lens | D line | 11.747 | mm | 0.117 | printed | below the table of EXAMPLE 1 |
| f_I_II | focal length of the objective and field lens | D line | 6.895 | mm | 0.069 | printed | below the table of EXAMPLE 1 |
| f_III | focal length of the prism | D line | 36.423 | mm | 0.364 | printed | below the table of EXAMPLE 1 |
| f_IV | focal length of the eye lens | D line | 49.343 | mm | 0.493 | printed | below the table of EXAMPLE 1 |
| f_III_IV | focal length of the prism and eye lens | D line | 21.177 | mm | 0.212 | printed | below the table of EXAMPLE 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an apparent half field of 10.66 degrees, that is the field behind the eyepiece.
- Calculated for an object at infinity: magnification 0.327; the light reaches the eye with -1.43
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The magnification is the printed focal length of the objective and field lens divided by that of
  the prism and eye lens, as the patent says.
- The patent prints -1.25 diopters for the light that leaves the finder.
- The printed focal lengths are 0.3 to 0.8 % shorter than calculated, because the patent prints the
  D line indices but calculated them for a shorter wavelength (green).
- Surface 1 is a baffle, surface 6 a mask at the picture inside the finder; masks of other shape
  (panorama) can be put there.
- The radius of the aspheric surfaces is 1 divided by the printed C.
- The table was read by an AI from the text of the patent and traced before it was taken.
