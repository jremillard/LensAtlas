# Projection television lens with gap for a mirror, 41.02 mm F/4.5, embodiment 14

- lens: US5442484A/embodiment-14
- source: US5442484A
- example: Embodiment 14, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 41.02
- f_number: 4.5
- half_field_deg: 43.41
- magnification: -0.06897
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a rear projection television with liquid crystal panels, by Mitsubishi Electric. There is
a long gap between the front group and the rest, so that a mirror fits inside the lens and folds the
light path: the set becomes thin. The lens looks at the panel straight on (telecentric), through a
glass block that stands for the prisms that join red, green and blue.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 513.5987 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 247.63993 | 17 | 1.69680/55.5 |  |
| 2 | 869.53816 | 0.1 | air |  |
| 3 | 180.49687 | 5 | 1.61293/37.0 |  |
| 4 | 59.1565 | 21.82 | air |  |
| 5 | 394.02309 | 4 | 1.63854/55.4 |  |
| 6 | 71.68554 | 93 | air |  |
| 7 | 779.91992 | 14 | 1.80518/25.5 |  |
| 8 | -123.1069 | 11.71 | air |  |
| 9 | infinity | 62.12 | air | stop |
| 10 | -61.94791 | 2.8 | 1.80518/25.5 |  |
| 11 | 132.49952 | 25.5 | 1.71300/53.9 |  |
| 12 | -60.68283 | 0.1 | air |  |
| 13 | 128.0233 | 24.23 | 1.67790/55.5 |  |
| 14 | -144.33425 | 0.12 | air |  |
| 15 | -545.16245 | 3.58 | 1.49154/57.8 | asphere |
| 16 | 1525.448159 | 20 | air | asphere |
| 17 | infinity | 71 | 1.51680/64.2 |  |
| 18 | infinity | 16.50145 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 102 | -1.3592E-07 | 5.44483E-11 | 5.11768E-15 | 4.24992E-18 |
| 16 | -2000 | 3.95527E-07 | 1.29353E-11 | 2.57261E-14 | 5.92184E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.02 | mm | 0.164 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints 1.68554 for the radius of surface 6. The later patent US5671993A of
  the same family prints 71.68554, and with that the focal length of the first group is as printed.
- Misprint: the patent prints -132.49952 for the radius of surface 11. US5671993A prints 132.49952,
  and with that the focal length is as printed.
- The object is the screen. Its distance is calculated from the printed magnification 14.5, and so
  is the distance of the panel behind the last surface.
- The printed indices are those of the yellow d line; the printed focal lengths fit the green e
  line, so they are about 0.2 % (whole lens) and 0.6 % (first group) shorter than calculated.
- The patent prints f1 = 80.79 without the minus sign.
- Focal length of the first group: printed -80.79, calculated -81.25.
- The table was read by an AI from the text of the patent and traced before it was taken.
