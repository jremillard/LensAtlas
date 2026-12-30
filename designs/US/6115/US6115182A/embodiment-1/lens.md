# Zoom viewfinder with real image, 0.42 to 0.8 times

- lens: US6115182A/embodiment-1
- source: US6115182A
- example: Table 1 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- half_field_deg: 26.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Real-time optical finder
system". It has 6 elements and 5 aspheric surfaces and shows the scene 0.42 to 0.8 times as large as
the bare eye sees it. A half mirror in the prism shows frames and marks at the same distance as the
picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2940 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d1 | d3 | d7 |
|---|---|---|---|---|
| 1 | 26.5 | 4.51 | 16.32 | 0.7 |
| 2 | 13 | 0 | 8.27 | 13.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air |  |
| 2 | -11.59 | 1.5 | 1.49176 / 57.3 | element 1, asphere |
| 3 | 20.47 | d3 | air |  |
| 4 | 8.16 | 3.51 | 1.49176 / 57.3 | element 2, asphere |
| 5 | -9.5 | 0.2 | air |  |
| 6 | -8.86 | 1.5 | 1.58547 / 29.8 | element 3 |
| 7 | -28.5 | d7 | air | asphere |
| 8 | infinity | 16 | air |  |
| 9 | 12.15 | 2.5 | 1.49176 / 57.3 | element 4 |
| 10 | -29.18 | 4.6 | air | asphere |
| 11 | infinity | 4 | air |  |
| 12 | infinity | 7.87 | 1.49176 / 57.3 | prism, first part up to the half mirror |
| 13 | infinity | 13.83 | 1.49176 / 57.3 | prism, second part |
| 14 | infinity | 1.2 | air |  |
| 15 | 23.08 | 2.6 | 1.49176 / 57.3 | element 5, asphere |
| 16 | -16.24 | 1.2 | air |  |
| 17 | -15.11 | 1.2 | 1.49176 / 57.3 | element 6 |
| 18 | -17.29 | 12 | air |  |
| 19 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 0.0002725 | -2.463E-06 |
| 4 | 0 | 6.713E-05 | 9.59E-06 |
| 7 | 0 | 0.0004115 | 1.394E-05 |
| 10 | 0 | 0.0004558 | -5.333E-06 |
| 15 | 0 | -7.489E-05 | 3.324E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.42 |  | 0.007 | printed | Table 1 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.8 |  | 0.007 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for the object at 2940 mm: magnifications 0.419, 0.802 in the positions 1 to 2; the
  light reaches the eye with -1.03 to -1.00 diopters. The picture is upside down in the calculation;
  the mirrors or prisms of the real finder turn it upright.
- The table is for an object 2940 mm in front of surface 1. The light reaches the eye as if it came
  from about 1 m, as printed (D = -1.0 diopters).
- Surfaces 11, 14 and 19 are flat planes in air; surface 19 is the pupil of the eye.
- The table was read by an AI from the text of the patent and traced before it was taken.
