# Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 17

- lens: US5442484A/embodiment-17
- source: US5442484A
- example: Embodiment 17, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 41.0
- f_number: 4.5
- half_field_deg: 43.3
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

- Object at a distance of 513.627 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 241.86167 | 17 | 1.69680/55.5 |  |
| 2 | 1042.70429 | 0.2 | air |  |
| 3 | 197.11785 | 5 | 1.61293/37.0 |  |
| 4 | 60.44744 | 21.03 | air |  |
| 5 | 352.58126 | 4 | 1.63854/55.4 |  |
| 6 | 69.85648 | 93 | air |  |
| 7 | 637.3551 | 14 | 1.80518/25.5 |  |
| 8 | -125.28619 | 11.45 | air |  |
| 9 | infinity | 59.18 | air | stop |
| 10 | -60.25897 | 3 | 1.80518/25.5 |  |
| 11 | 132.82538 | 25.5 | 1.71300/53.9 |  |
| 12 | -58.94358 | 0.2 | air |  |
| 13 | 120.98851 | 22 | 1.65020/55.7 |  |
| 14 | -145.87655 | 0.2 | air |  |
| 15 | -713.93564 | 3 | 1.52540/56.3 | asphere |
| 16 | 1131.46191 | 20 | air | asphere |
| 17 | infinity | 71 | 1.51680/64.2 |  |
| 18 | infinity | 16.49533 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 200.952916 | -1.06096E-07 | 5.89142E-11 | 7.36031E-15 | 7.01461E-18 |
| 16 | 404.800069 | 3.74221E-07 | 1.90386E-11 | 3.10185E-14 | 6.70009E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41 | mm | 0.164 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. Its distance is calculated from the printed magnification 14.5, and so
  is the distance of the panel behind the last surface.
- The printed indices are those of the yellow d line; the printed focal lengths fit the green e
  line, so they are about 0.2 % (whole lens) and 0.6 % (first group) shorter than calculated.
- Focal length of the first group: printed -81.76, calculated -82.22.
- The table was read by an AI from the text of the patent and traced before it was taken.
