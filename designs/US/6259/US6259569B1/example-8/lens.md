# Zoom viewfinder, angular magnification 0.37 to 1.66

- lens: US6259569B1/example-8
- source: US6259569B1
- example: Example 8, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 3
- object: infinity
- half_field_deg: 27.6 to 6.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder with a real picture inside, by Minolta. Four lenses in three groups form an
upside-down picture and zoom 4.5 times, a prism (drawn unfolded as a glass block) turns it
upright, and one eyepiece lens shows it to the eye.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13, the pupil of the eye.
- Aperture: not given. No expected value depends on it. Use a pupil of 2 mm at the eye for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 0.37 | 27.6 | 0.8 | 13 | 12.963 |
| 2 | 0.78 | 13.5 | 5.506 | 6.1 | 15.157 |
| 3 | 1.66 | 6.3 | 11.839 | 0.827 | 14.098 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.197 | 2.5 | 1.4914 / 57.82 | element 1 |
| 2 | -66.489 | d2 | air |  |
| 3 | -124.137 | 1 | 1.58323 / 30.48 | element 2 |
| 4 | 26.541 | 1.7 | air |  |
| 5 | -8.689 | 1 | 1.58323 / 30.48 | element 3 |
| 6 | 15.7572 | d6 | air |  |
| 7 | 14.358 | 3.5 | 1.60311 / 60.74 | element 4 |
| 8 | -7.867 | d8 | air |  |
| 9 | 20 | 24.575 | 1.4914 / 57.82 | erecting prism, unfolded, the front face is a lens |
| 10 | infinity | 0.5 | air |  |
| 11 | 21.005 | 2 | 1.4914 / 57.82 | element 5 |
| 12 | -15.01 | 13 | air |  |
| 13 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 3.475000E-05 | -1.386000E-06 | -1.109000E-09 |
| 4 | 0 | -2.423000E-04 | -5.238000E-06 | -7.934000E-09 |
| 7 | 0 | -4.667000E-04 | 1.615000E-06 | 1.921000E-08 |
| 8 | 0 | 1.663000E-04 | -3.032000E-06 | 1.524000E-08 |
| 11 | -3 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.37 |  | 0.012 | printed | text, data of the example |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.78 |  | 0.012 | printed | text, data of the example |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.66 |  | 0.012 | printed | text, data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The convergence of the light at the eye comes out as -0.8 dioptres (1/m) in all positions for an
  object at infinity. The patent prints -0.5, -0.5 and -0.6 and does not say for what place and
  object distance.
- The aspheric table prints the radius of surface 8 without its minus sign. The minus sign of the
  construction table is used: only so do the printed magnifications come out.
- The asphere formula of the patent has the letter for 1 + K; 1 is subtracted here.
- The other ten examples of the patent are left out: their aspheric tables are missing in the text
  of the patent office, which prints the table before twice.
- The table was read by an AI from the text of the patent and traced before it was taken.
