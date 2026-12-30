# Zoom viewfinder, angular magnification 0.52 to 0.93

- lens: US6154314A/embodiment-8
- source: US6154314A
- example: Embodiment 8, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.52 to 0.93 times as large as
without it. The patent's title is "Real image mode variable magnification finder". Prisms are listed
as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 14.
- Aperture: 5 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 |
|---|---|---|---|---|
| 1 | 0.52 | 24.6 | 5.7256 | 0.5915 |
| 2 | 0.74 | 16.4 | 2.7645 | 3.1703 |
| 3 | 0.93 | 12.8 | 1.3323 | 5.4803 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.15054 | 0.9255 | 1.58423 / 30.49 |  |
| 2 | 15.9413 | d2 | air |  |
| 3 | 10.4761 | 4.035 | 1.52542 / 55.78 | asphere |
| 4 | -5.8587 | d4 | air | asphere |
| 5 | 8.3407 | 1.4749 | 1.58423 / 30.49 | asphere |
| 6 | 7.0769 | 0.9512 | air | asphere |
| 7 | infinity | 12 | 1.52542 / 55.78 |  |
| 8 | infinity | 1.9886 | air |  |
| 9 | infinity | -0.1 | air |  |
| 10 | 9.9922 | 18.933 | 1.52542 / 55.78 |  |
| 11 | infinity | 1.3841 | air |  |
| 12 | 17.3947 | 2.9191 | 1.49241 / 57.66 | asphere |
| 13 | -12.2131 | 15.92 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.0019 | -1.6308E-03 | -5.7533E-05 | 4.359E-06 | -1.0068E-06 |
| 4 | 0.0198 | -2.3932E-06 | -3.1963E-05 | -1.1912E-07 | -1.1871E-07 |
| 5 | -0.0071 | 3.4406E-04 | 1.5239E-06 | 5.3625E-06 | -1.3708E-06 |
| 6 | 0.1238 | 5.8122E-04 | -1.1524E-05 | 2.524E-05 | -4.1229E-06 |
| 12 | -2.0826 | -1.8796E-04 | 3.5615E-06 | -5.2833E-08 | 2.1222E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.52 |  | 0.0031 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.74 |  | 0.0052 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.93 |  | 0.0037 | printed | head of the table |
| fr | focal length of surfaces 12 to 13 |  | 15.062 | mm | 0.06 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.66 to -0.46 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.33 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The convergence of the light changes more from position to position here than in the other finders
  of the patent. The spaces are as printed.
- The table was read by a program and not by a person.
