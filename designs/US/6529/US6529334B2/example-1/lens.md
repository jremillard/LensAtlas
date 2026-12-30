# Zoom telescope, angular magnification 20.54 to 60.74

- lens: US6529334B2/example-1
- source: US6529334B2
- example: Example 1, in text.md
- type: afocal telescope
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

An afocal system with variable magnification: the eye looks through it and sees the object 20.54 to
60.74 times as large as without it. The patent's title is "Eyepiece variable focal length optics".
Prisms are listed as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 21.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 180 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | half field (deg) | d10 | d13 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|
| 1 | 1 | 49.391 | 27.385 | 0.3 | 46.771 | 21 |
| 2 | 0.6 | 42.637 | 59.912 | 7.3 | 13.999 | 23.6 |
| 3 | 0.5 | 40.906 | 81.593 | 0.3 | 1.03 | 27.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 178.4 | 16.7 | 1.497 / 81.6 |  |
| 2 | -198.4 | 2.4 | air |  |
| 3 | -198.4 | 6 | 1.67003 / 47.3 |  |
| 4 | -1583.3 | 218.8 | air |  |
| 5 | -171.7 | 2.6 | 1.5168 / 64.2 |  |
| 6 | -243.9 | 78 | air |  |
| 7 | infinity | 47.6 | 1.5168 / 64.2 |  |
| 8 | infinity | 7 | air |  |
| 9 | infinity | 53.6 | 1.5168 / 64.2 |  |
| 10 | infinity | d10 | air |  |
| 11 | -21.073 | 6 | 1.84666 / 23.8 |  |
| 12 | -14 | 2.5 | 1.62041 / 60.3 |  |
| 13 | 54 | d13 | air |  |
| 14 | 104 | 2.8 | 1.84666 / 23.8 |  |
| 15 | 33.306 | 14.62 | 1.62041 / 60.3 |  |
| 16 | -57.456 | d16 | air |  |
| 17 | 68 | 8.44 | 1.62041 / 60.3 |  |
| 18 | -96.466 | d18 | air |  |
| 19 | 22.152 | 5.15 | 1.58913 / 61.2 |  |
| 20 | 29.44 | d20 | air | |
| 21 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fo | focal length of surfaces 1 to 6 |  | 500 | mm | 2 | printed | printed with the table |
| fe_1 | focal length of surfaces 7 to 20 | position 1 | 24.4 | mm | 0.0976 | printed | printed with the table |
| fe_2 | focal length of surfaces 7 to 20 | position 2 | 11.7 | mm | 0.05 | printed | printed with the table |
| fe_3 | focal length of surfaces 7 to 20 | position 3 | 8.3 | mm | 0.05 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 to -0.96 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.89 dioptres of that.
- The table was read by a program and not by a person.
