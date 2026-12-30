# Zoom viewfinder, angular magnification 0.4 to 1.54

- lens: US6560036B2/embodiment-3
- source: US6560036B2
- example: Embodiment 3, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.4 to 1.54 times as large as without
it. The patent's title is "Real image type view finder". Prisms are listed as plane blocks of glass,
so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 16.
- Aperture: 5 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.4 | 25.2 | 0.7165 | 2.5976 | 8.9643 |
| 2 | not given | not given | 4.4523 | 1.4784 | 6.3491 |
| 3 | 1.54 | 6.2 | 6.4168 | 4.8183 | 1.0434 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.7724 | 2.8695 | 1.49241 / 57.66 |  |
| 2 | -16.3135 | d2 | air | asphere |
| 3 | -18.6363 | 0.85 | 1.58423 / 30.49 |  |
| 4 | 7.4811 | d4 | air | asphere |
| 5 | -8.4576 | 0.8 | 1.58423 / 30.49 |  |
| 6 | 80.2126 | d6 | air |  |
| 7 | 8.5109 | 3.4 | 1.49241 / 57.66 | asphere |
| 8 | -8.452 | 1.6 | air | asphere |
| 9 | infinity | 17.4556 | 1.52542 / 55.78 |  |
| 10 | infinity | 3.0655 | air |  |
| 11 | infinity | 1.1 | air |  |
| 12 | 24.5365 | 28.15 | 1.52542 / 55.78 |  |
| 13 | infinity | 1.2 | air |  |
| 14 | 16.8225 | 2.3195 | 1.49241 / 57.66 | asphere |
| 15 | -27.6475 | 16.5 | air |  |
| 16 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -5.7757 | 1.0682E-04 | -2.2922E-06 | 3.947E-08 | -1.9498E-12 |
| 4 | -1.4369 | -5.3276E-04 | -3.9697E-05 | 1.8773E-05 | -1.7799E-06 |
| 7 | -2.0847 | -1.9164E-04 | 1.5882E-05 | 9.7254E-07 | -1.5916E-08 |
| 8 | -0.4188 | 2.8884E-04 | 1.969E-07 | 1.3051E-06 | 1.2906E-09 |
| 14 | 1.003 | -9.4555E-05 | 4.0781E-07 | -5.1764E-08 | 8.0882E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.54 |  | 0.0062 | printed | head of the table |
| fe | focal length of surfaces 9 to 15 |  | 21.01 | mm | 0.084 | printed | printed with the table |
| f1 | focal length of surfaces 1 to 2 |  | 15.6586 | mm | 0.063 | printed | printed with the table |
| f2 | focal length of surfaces 3 to 4 |  | -9.0288 | mm | 0.036 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance is not read from the patent. 3000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.11 dioptres of that.
- The patent prints A8 of surface 14 as +5.1764E-08. The sign must be a misprint: with it the edge
  of the field is blurred by 4 to 5 dioptres, with the minus sign by less than 1, as in the other
  examples.
- The table was read by a program and not by a person.
