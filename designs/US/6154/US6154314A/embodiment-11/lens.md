# Zoom viewfinder, angular magnification 0.43 to 1.01

- lens: US6154314A/embodiment-11
- source: US6154314A
- example: Embodiment 11, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.43 to 1.01 times as large as
without it. The patent's title is "Real image mode variable magnification finder". Prisms are listed
as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: surface 14.
- Aperture: 4 mm diameter at the stop.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 0.43 | 7.0945 | 2.963 | 2.1845 |
| 2 | 0.62 | 3.4544 | 2.5256 | 5.1436 |
| 3 | 1.01 | 0.7065 | 0.7863 | 10.7429 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.8547 | 0.8455 | 1.58423 / 30.49 |  |
| 2 | 9.546 | d2 | air | asphere |
| 3 | 9.1287 | 1.2708 | 1.49241 / 57.66 | asphere |
| 4 | 134.869 | d4 | air |  |
| 5 | 14.2838 | 1.4317 | 1.49241 / 57.66 |  |
| 6 | -11.5139 | d6 | air | asphere |
| 7 | 44.8471 | 13 | 1.52542 / 55.78 | asphere |
| 8 | infinity | 1.5 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 9.7294 | 25.2584 | 1.52542 / 55.78 |  |
| 11 | -38.864 | 0.5331 | air |  |
| 12 | 11.7943 | 2.2333 | 1.52542 / 55.78 | asphere |
| 13 | -782.9968 | 18.0423 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -15.4154 | 1.3441E-03 | -8.3582E-05 | 3.5629E-06 | -7.5913E-08 |
| 3 | 1.2541 | -1.1785E-03 | 3.4215E-05 | -4.7144E-06 | 1.7339E-07 |
| 6 | -5.9059 | -1.9955E-04 | -3.2089E-05 | 2.3699E-06 | -3.6817E-08 |
| 7 | 21.7319 | -1.7479E-04 | -2.5396E-04 | 9.3616E-05 | -9.4803E-06 |
| 12 | 0.9977 | -1.9591E-04 | -3.2572E-06 | 1.3829E-07 | -2.6559E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.43 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.62 |  | 0.0055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.01 |  | 0.0055 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance is not read from the patent. 2000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The light leaves with a convergence of -0.67 to -0.52 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.18 dioptres of that.
- The meaning of the letters of the aspheric table was chosen so that real rays come together.
- The table was read by a program and not by a person.
