# Projection television lens with gap for a mirror, 41.01 mm F/4.5, embodiment 12

- lens: US5442484A/embodiment-12
- source: US5442484A
- example: Embodiment 12, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 41.01
- f_number: 4.5
- half_field_deg: 43.25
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

- Object at a distance of 514.8485 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 218.4884 | 17 | 1.69680/55.5 |  |
| 2 | 1028.03053 | 0.1 | air |  |
| 3 | 196.0458 | 5 | 1.61293/37.0 |  |
| 4 | 57.99843 | 21.5 | air |  |
| 5 | 425.30204 | 4 | 1.63854/55.4 |  |
| 6 | 68.23706 | 95 | air |  |
| 7 | 240.48781 | 14 | 1.69894/30.1 |  |
| 8 | -121.43348 | 3.31 | air |  |
| 9 | infinity | 60.91 | air | stop |
| 10 | -56.74421 | 3.91 | 1.84666/23.8 |  |
| 11 | 192.38945 | 26 | 1.69680/55.5 |  |
| 12 | -57.8563 | 0.1 | air |  |
| 13 | 120.39684 | 23 | 1.62299/58.1 |  |
| 14 | -141.16501 | 0.1 | air |  |
| 15 | -510.31629 | 3 | 1.49154/57.8 | asphere |
| 16 | -1065.78653 | 20 | air | asphere |
| 17 | infinity | 71 | 1.51680/64.2 |  |
| 18 | infinity | 16.39123 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 102.380758 | 3.49514E-08 | 7.60766E-11 | 1.02687E-14 | 9.26386E-18 |
| 16 | -2000 | 4.03383E-07 | 5.5904E-11 | 4.61159E-14 | 5.54591E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.01 | mm | 0.164 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. Its distance is calculated from the printed magnification 14.5, and so
  is the distance of the panel behind the last surface.
- The printed indices are those of the yellow d line; the printed focal lengths fit the green e
  line, so they are about 0.2 % (whole lens) and 0.6 % (first group) shorter than calculated.
- Focal length of the first group: printed -77.81, calculated -78.25.
- The table was read by an AI from the text of the patent and traced before it was taken.
