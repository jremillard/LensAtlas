# Zoom viewfinder with a picture inside, 8 elements, 0.685 to 2.016 times

- lens: US6671461B2/example-11
- source: US6671461B2
- example: Numerical data 11 in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 26.509 to 8.803
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 8 elements and 6 aspheric surfaces and shows the scene 0.685 to 2.016 times as large
as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: 15.7651 behind surface 16, as printed in the patent.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 26.509 | 25.8073 | 0.9957 | 3.5101 |
| 2 | 15.216 | 13.2103 | 9.3832 | 4.5817 |
| 3 | 8.803 | 8.2556 | 20.5408 | 1.644 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.2936 | 1.3442 | 1.58423 / 30.49 | element 1 |
| 2 | 16.8814 | d2 | air | asphere |
| 3 | 14.1167 | 4.152 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -20.484 | d4 | air |  |
| 5 | -20.2406 | 0.9963 | 1.58423 / 30.49 | element 3 |
| 6 | 14.9676 | d6 | air | asphere |
| 7 | 41.4899 | 14.6927 | 1.52542 / 55.78 | element 4 |
| 8 | -17.9428 | 0.5 | air | asphere |
| 9 | 34.5533 | 39.7402 | 1.52542 / 55.78 | element 5 |
| 10 | -28.4392 | 4.551 | air |  |
| 11 | infinity | 7.9719 | air | field frame |
| 12 | -9.6322 | 3.1829 | 1.58423 / 30.49 | element 6, asphere |
| 13 | -10.6815 | 1.6105 | air |  |
| 14 | 19.4893 | 1 | 1.58423 / 30.49 | element 7 |
| 15 | 13.649 | 5.4672 | 1.49241 / 57.66 | element 8 |
| 16 | -12.4053 | 15.7651 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.3018 | -1.08269E-04 | 9.30175E-07 | -1.42679E-09 |
| 3 | -0.1791 | -1.31719E-04 | 1.67274E-07 | -6.28754E-10 |
| 6 | -0.0761 | -1.10385E-04 | -3.75495E-07 | 2.90075E-09 |
| 8 | 0.1945 | 3.40022E-05 | -8.32444E-08 | 2.90545E-09 |
| 12 | 0 | -2.80853E-04 | -6.97108E-06 | 0 |
| 16 | 0 | 3.07353E-05 | 9.18614E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.685 |  | 0.0323 | printed | Numerical data 11 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 1.175 |  | 0.0323 | printed | Numerical data 11 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 2.016 |  | 0.0323 | printed | Numerical data 11 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 10.289 | mm | 0.021 | printed | Numerical data 11 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 17.629 | mm | 0.035 | printed | Numerical data 11 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 30.259 | mm | 0.061 | printed | Numerical data 11 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 15.01 | mm | 0.03 | printed | Numerical data 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.685, 1.174, 2.017 in the positions 1 to 3;
  the light reaches the eye with -0.34 to 0.85 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -0.49, -0.49, -0.49 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- Numbers that are missing or misprinted in this patent, but agree in the other two: Abbe number of
  surface 14: printed 3.049, used 30.49.
- The table prints d3 = 4.512, in all three patents. The three focal lengths of the objective are
  then up to 0.3 % too long; with 4.152 (two digits exchanged) they follow to 5 digits, and all
  positions give the same -0.48 diopters. 4.152 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
