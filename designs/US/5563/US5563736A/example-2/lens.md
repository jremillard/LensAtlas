# Viewfinder, 0.355 times

- lens: US5563736A/example-2
- source: US5563736A
- example: EXAMPLE 2 in text.md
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
lens, all of plastic. Three faces are aspheric. It shows the scene 0.35 times as large as the bare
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
  of 1.95 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.3 | air | baffle |
| 2 | -31.2098 | 1.817 | 1.492 / 57.4 | element 1 |
| 3 | -6.6537309 | 5.383 | air | asphere |
| 4 | 4.5279295 | 5.424 | 1.492 / 57.4 | element 2, asphere |
| 5 | infinity | 1.25 | air |  |
| 6 | infinity | 0.318 | air | mask at the picture |
| 7 | infinity | 31.9 | 1.59 / 30.9 | element 3 |
| 8 | -21.67 | 0.5 | air |  |
| 9 | 23.38765 | 1.767 | 1.492 / 57.4 | element 4, asphere |
| 10 | infinity | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | -132.317804 | -4.06818E-02 | 3.62635E-02 | -2.40947E-02 | 9.81884E-03 | -2.34392E-03 | 3.18628E-04 | -2.27136E-05 | 6.56506E-07 |
| 4 | -1.40562 | -5.55272E-05 | -1.03686E-07 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 3.3544E-04 | -1.77954E-04 | 3.87553E-05 | -4.63037E-06 | 3.16392E-07 | -1.20532E-08 | 2.36207E-10 | -1.85011E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.355 |  | 0.006 | printed | EXAMPLE 2 in text.md |
| f_I | focal length of the objective | D line | 16.718 | mm | 0.167 | printed | below the table of EXAMPLE 2 |
| f_II | focal length of the field lens | D line | 9.17 | mm | 0.092 | printed | below the table of EXAMPLE 2 |
| f_I_II | focal length of the objective and field lens | D line | 7.3611 | mm | 0.074 | printed | below the table of EXAMPLE 2 |
| f_III | focal length of the prism | D line | 36.423 | mm | 0.364 | printed | below the table of EXAMPLE 2 |
| f_IV | focal length of the eye lens | D line | 47.365 | mm | 0.474 | printed | below the table of EXAMPLE 2 |
| f_III_IV | focal length of the prism and eye lens | D line | 20.713 | mm | 0.207 | printed | below the table of EXAMPLE 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an apparent half field of 11.27 degrees, that is the field behind the eyepiece.
- Calculated for an object at infinity: magnification 0.356; the light reaches the eye with -1.19
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The magnification is the printed focal length of the objective and field lens divided by that of
  the prism and eye lens, as the patent says.
- The patent prints -1.0 diopters for the light that leaves the finder.
- The printed focal lengths are 0.3 to 0.8 % shorter than calculated, because the patent prints the
  D line indices but calculated them for a shorter wavelength (green).
- Surface 1 is a baffle, surface 6 a mask at the picture inside the finder; masks of other shape
  (panorama) can be put there.
- The radius of the aspheric surfaces is 1 divided by the printed C.
- The table was read by an AI from the text of the patent and traced before it was taken.
