# Zoom viewfinder, angular magnification 0.56 to 1.95

- lens: US6560036B2/embodiment-7
- source: US6560036B2
- example: Embodiment 7, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.56 to 1.95 times as large as
without it. The patent's title is "Real image type view finder". Prisms are listed as plane blocks
of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 5.8 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 0.56 | 1 | 11.1968 | 4.3499 |
| 2 | not given | 6.4721 | 5.5961 | 4.4785 |
| 3 | 1.95 | 10.807 | 3.8554 | 1.8843 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.5153 | 7.2532 | 1.49241 / 57.66 | asphere |
| 2 | -42.8141 | d2 | air | asphere |
| 3 | -27.0058 | 1 | 1.58423 / 30.49 | asphere |
| 4 | 6.5587 | d4 | air | asphere |
| 5 | -6.0311 | 1 | 1.58423 / 30.49 | asphere |
| 6 | -12.2696 | d6 | air |  |
| 7 | -9.8837 | 3.8942 | 1.49241 / 57.66 | asphere |
| 8 | -5.6473 | 0.5 | air | asphere |
| 9 | 12.3615 | 30.3941 | 1.52542 / 55.78 | asphere |
| 10 | -88.4033 | 1.7969 | air |  |
| 11 | infinity | 1.8361 | air |  |
| 12 | -71.3837 | 17.5214 | 1.52542 / 55.78 | asphere |
| 13 | -15.1669 | 1.4283 | air |  |
| 14 | 29.5261 | 3.3776 | 1.52542 / 55.78 | asphere |
| 15 | -27.4313 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.0025 | 1.6129E-05 | -1.6562E-08 | -5.2942E-10 | 2.4014E-12 |
| 2 | -7.5644 | 7.9439E-05 | -6.4247E-07 | 3.1685E-09 | -6.4309E-12 |
| 3 | -0.0034 | 2.4666E-04 | -5.6037E-06 | 6.6385E-08 | -2.8442E-10 |
| 4 | -7.1076 | 2.5295E-03 | -6.8773E-05 | 9.542E-07 | -4.3823E-09 |
| 5 | -0.1215 | 5.1814E-04 | -1.1126E-04 | 1.2404E-05 | -2.0551E-07 |
| 7 | -3.8513 | -1.9076E-03 | 2.4277E-05 | -4.9073E-06 | 1.3939E-07 |
| 8 | -1.1916 | -6.7233E-04 | -2.0707E-05 | 2.8726E-07 | -2.4127E-08 |
| 9 | -0.001 | 1.8337E-04 | -5.8677E-06 | 8.9164E-08 | -5.5392E-10 |
| 12 | 0 | 1.4506E-03 | -5.4943E-05 | 0 | 0 |
| 14 | 0 | -1.7615E-04 | 2.6922E-06 | 0 | 0 |
| 15 | 0 | -1.261E-04 | 2.3118E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.56 |  | 0.0055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.95 |  | 0.0078 | printed | head of the table |
| fe | focal length of surfaces 11 to 15 |  | 15.01 | mm | 0.06 | printed | printed with the table |
| f1 | focal length of surfaces 1 to 2 |  | 26.2862 | mm | 0.11 | printed | printed with the table |
| f2 | focal length of surfaces 3 to 4 |  | -8.9343 | mm | 0.036 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance is not read from the patent. 3000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The light leaves with a convergence of -0.48 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.28 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by a program and not by a person.
