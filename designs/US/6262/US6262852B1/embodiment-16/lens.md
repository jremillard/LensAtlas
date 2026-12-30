# Zoom viewfinder, angular magnification 0.4 to 1.06

- lens: US6262852B1/embodiment-16
- source: US6262852B1
- example: Embodiment 16, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.4 to 1.06 times as large as without
it. The patent's title is "Real image mode finder and camera using the same". Prisms are listed as
plane blocks of glass, so the light path is unfolded.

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

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.4 | 25.1 | 8.5237 | 1.3828 | 1.9 |
| 2 | not given | not given | 3.7507 | 3.0769 | 4.9789 |
| 3 | 1.06 | 9 | 0.703 | 0.7 | 10.4036 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.3306 | 0.8 | 1.58423 / 30.49 |  |
| 2 | 10.4465 | d2 | air | asphere |
| 3 | 7.1022 | 1.5537 | 1.49241 / 57.66 | asphere |
| 4 | -124.9852 | d4 | air |  |
| 5 | 18.0865 | 1.5397 | 1.49241 / 57.66 |  |
| 6 | -13.2339 | d6 | air | asphere |
| 7 | -36.7719 | 14.4 | 1.52542 / 55.78 | asphere |
| 8 | infinity | 1.5 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 10.6 | 26.4003 | 1.52542 / 55.78 |  |
| 11 | infinity | 1.6984 | air |  |
| 12 | 13.7688 | 2.221 | 1.49241 / 57.66 | asphere |
| 13 | -31.3886 | 17.3 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.2661 | -3.3586E-04 | 8.2042E-05 | -2.5525E-06 | -4.2719E-07 |
| 3 | -0.0738 | -7.0577E-04 | 6.0184E-05 | -6.6797E-06 | 2.8699E-07 |
| 6 | -7.9825 | -6.849E-05 | 9.334E-06 | -7.9317E-07 | 9.2245E-08 |
| 7 | -21.8838 | -4.9472E-04 | -2.6247E-05 | 9.0546E-06 | -6.9183E-07 |
| 12 | 1.2639 | -2.0656E-04 | 3.5918E-06 | -2.0259E-07 | 3.4944E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.0016 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.06 |  | 0.006 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.57 to -0.20 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.24 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The convergence of the light changes more from position to position here than in the other finders
  of the patent. The spaces are as printed.
- The table was read by a program and not by a person.
