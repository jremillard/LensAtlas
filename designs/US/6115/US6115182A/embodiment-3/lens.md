# Zoom viewfinder with real image, 0.42 to 0.79 times

- lens: US6115182A/embodiment-3
- source: US6115182A
- example: Table 3 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Real-time optical finder
system". It has 6 elements and 5 aspheric surfaces and shows the scene 0.42 to 0.79 times as large
as the bare eye sees it. A half mirror in the prism shows frames and marks at the same distance as
the picture.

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

| position | half field (deg) | d1 | d3 | d8 |
|---|---|---|---|---|
| 1 | 26 | 4.51 | 17.23 | 17.7 |
| 2 | 13.3 | 0.59 | 9.82 | 29.02 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air |  |
| 2 | -9.93 | 1.5 | 1.49176 / 57.3 | element 1, asphere |
| 3 | 16.45 | d3 | air |  |
| 4 | infinity | 0 | air |  |
| 5 | 8.71 | 3.01 | 1.49176 / 57.3 | element 2, asphere |
| 6 | -9.3 | 0.2 | air |  |
| 7 | -8.83 | 1.5 | 1.58547 / 29.8 | element 3 |
| 8 | -21.74 | d8 | air | asphere |
| 9 | 14.25 | 2.5 | 1.49176 / 57.3 | element 4, asphere |
| 10 | -20.25 | 4 | air |  |
| 11 | infinity | 4 | air |  |
| 12 | infinity | 6.27 | 1.49176 / 57.3 | prism, first part up to the half mirror |
| 13 | infinity | 12.23 | 1.49176 / 57.3 | prism, second part |
| 14 | infinity | 0.2 | air |  |
| 15 | 15.33 | 2.81 | 1.49176 / 57.3 | element 5, asphere |
| 16 | -28.76 | 0.61 | air |  |
| 17 | -15.82 | 2 | 1.49176 / 57.3 | element 6 |
| 18 | -13.09 | 12 | air |  |
| 19 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 0.0005005 | -6.183E-06 |
| 5 | 0 | 3.093E-06 | 1.088E-05 |
| 8 | 0 | 0.0002923 | 1.428E-05 |
| 9 | 0 | -0.0005102 | 2.543E-06 |
| 15 | 0 | -0.0001648 | 4.956E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.42 |  | 0.007 | printed | Table 3 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.79 |  | 0.007 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for the object at 2940 mm: magnifications 0.426, 0.788 in the positions 1 to 2; the
  light reaches the eye with -1.01 to -0.99 diopters. The picture is upside down in the calculation;
  the mirrors or prisms of the real finder turn it upright.
- The table is for an object 2940 mm in front of surface 1. The light reaches the eye as if it came
  from about 1 m, as printed (D = -1.0 diopters).
- Surfaces 11, 14 and 19 are flat planes in air; surface 19 is the pupil of the eye.
- The table was read by an AI from the text of the patent and traced before it was taken.
