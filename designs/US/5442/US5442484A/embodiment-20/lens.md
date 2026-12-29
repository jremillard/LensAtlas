# Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 20

- lens: US5442484A/embodiment-20
- source: US5442484A
- example: Embodiment 20, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 41.0
- f_number: 4.5
- half_field_deg: 43.27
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

- Object at a distance of 519.2066 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.27 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 217.01481 | 13.73 | 1.69680/55.5 |  |
| 2 | 823.26087 | 0.1 | air |  |
| 3 | 155.37376 | 2.2 | 1.61293/37.0 |  |
| 4 | 57.95555 | 21.52 | air |  |
| 5 | 318.80893 | 2.2 | 1.63854/55.4 |  |
| 6 | 65.59215 | 97 | air |  |
| 7 | 635.45623 | 7 | 1.80518/25.5 |  |
| 8 | -123.42112 | 5.29 | air |  |
| 9 | infinity | 65.49 | air | stop |
| 10 | -66.86998 | 2.2 | 1.80518/25.5 |  |
| 11 | 113.84212 | 24.08 | 1.71300/53.9 |  |
| 12 | -60.77909 | 0.1 | air |  |
| 13 | 142.83715 | 16.21 | 1.69680/55.5 |  |
| 14 | -180.0848 | 0.1 | air |  |
| 15 | -1125.93847 | 2.2 | 1.52540/56.3 | asphere |
| 16 | -3193.16731 | 20 | air | asphere |
| 17 | infinity | 71 | 1.51680/64.2 |  |
| 18 | infinity | 16.51368 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 205.302614 | -1.43209E-07 | 4.36306E-11 | 3.52016E-15 | 4.59394E-18 |
| 16 | 2243.146704 | 3.01114E-07 | 3.95417E-12 | 2.12312E-14 | 5.05731E-18 |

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
- Focal length of the first group: printed -81.96, calculated -82.43.
- The table was read by an AI from the text of the patent and traced before it was taken.
