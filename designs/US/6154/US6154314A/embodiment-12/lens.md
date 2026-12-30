# Zoom viewfinder, angular magnification 0.49 to 1.03

- lens: US6154314A/embodiment-12
- source: US6154314A
- example: Embodiment 12, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.49 to 1.03 times as large as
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
- Stop: surface 13.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.49 | 25.9 | 7.0003 | 2.974 | 2.0417 |
| 2 | 0.68 | 17.2 | 3.4727 | 2.5182 | 5.1219 |
| 3 | 1.03 | 10.4 | 0.8225 | 0.896 | 10.7127 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.6496 | 1.0566 | 1.58423 / 30.49 |  |
| 2 | 10.6271 | d2 | air | asphere |
| 3 | 10.6401 | 1.3188 | 1.49241 / 57.66 | asphere |
| 4 | 61.9156 | d4 | air |  |
| 5 | 16.5339 | 1.7582 | 1.49241 / 57.66 |  |
| 6 | -11.8504 | d6 | air | asphere |
| 7 | 29.0315 | 17.7254 | 1.52542 / 55.78 | asphere |
| 8 | infinity | 0 | air |  |
| 9 | 966.4284 | 25.1705 | 1.52542 / 55.78 |  |
| 10 | -38.864 | 0.4203 | air |  |
| 11 | 11.3582 | 2.2535 | 1.52542 / 55.78 | asphere |
| 12 | 682.0047 | 18.0686 | air |  |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -15.4152 | 9.4512E-04 | -5.6294E-05 | 1.6416E-05 | -1.1763E-06 |
| 3 | 1.2543 | -9.9621E-04 | 6.95E-05 | 3.6228E-06 | -1.8403E-07 |
| 6 | -5.9055 | -4.8765E-04 | 5.9548E-05 | -2.4749E-06 | 6.7913E-08 |
| 7 | 21.7318 | -1.3853E-04 | -3.8638E-05 | 4.7901E-06 | -1.4494E-07 |
| 11 | 0.9975 | -2.0417E-04 | 1.0477E-05 | -5.456E-07 | 6.838E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.49 |  | 0.0032 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.68 |  | 0.0054 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.03 |  | 0.0041 | printed | head of the table |
| fr | focal length of surfaces 9 to 12 |  | 17.002 | mm | 0.068 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.42 to -0.01 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.26 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The convergence of the light changes more from position to position here than in the other finders
  of the patent. The spaces are as printed.
- The table was read by a program and not by a person.
