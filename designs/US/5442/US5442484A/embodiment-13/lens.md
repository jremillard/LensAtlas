# Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 13

- lens: US5442484A/embodiment-13
- source: US5442484A
- example: Embodiment 13, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 41.0
- f_number: 4.5
- half_field_deg: 43.34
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

- Object at a distance of 511.1318 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 208.10985 | 18 | 1.69680/55.5 |  |
| 2 | 760.71289 | 0.2 | air |  |
| 3 | 193.5054 | 5 | 1.61293/37.0 |  |
| 4 | 59.27085 | 21.03 | air |  |
| 5 | 342.67312 | 4 | 1.63854/55.4 |  |
| 6 | 70.22761 | 95 | air |  |
| 7 | 334.13001 | 14 | 1.69894/30.1 |  |
| 8 | -110.66841 | 3.3 | air |  |
| 9 | infinity | 54.88 | air | stop |
| 10 | -61.04168 | 11.64 | 1.84666/23.8 |  |
| 11 | 158.38334 | 26 | 1.69680/55.5 |  |
| 12 | -60.4816 | 0.2 | air |  |
| 13 | 128.04196 | 23 | 1.62299/58.1 |  |
| 14 | -141.07358 | 0.2 | air |  |
| 15 | -517.11596 | 3 | 1.49154/57.8 | asphere |
| 16 | -1346.4762 | 20 | air | asphere |
| 17 | infinity | 70 | 1.49154/57.8 |  |
| 18 | infinity | 1 | 1.51680/64.2 |  |
| 19 | infinity | 16.34647 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 100.776415 | 2.83045E-08 | 6.46495E-11 | 9.12131E-15 | 6.86409E-18 |
| 16 | -2000 | 3.8023E-07 | 4.47362E-11 | 3.44526E-14 | 4.32562E-18 |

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
- Focal length of the first group: printed -84.12, calculated -84.60.
- The table was read by an AI from the text of the patent and traced before it was taken.
