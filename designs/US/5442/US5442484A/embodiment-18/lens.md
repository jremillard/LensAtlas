# Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 18

- lens: US5442484A/embodiment-18
- source: US5442484A
- example: Embodiment 18, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 41.0
- f_number: 4.5
- half_field_deg: 43.33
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

- Object at a distance of 513.6021 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 246.28621 | 17 | 1.69680/55.5 |  |
| 2 | 1088.41351 | 0.2 | air |  |
| 3 | 206.70541 | 5 | 1.61293/37.0 |  |
| 4 | 61.27672 | 20.63 | air |  |
| 5 | 324.37105 | 4 | 1.63854/55.4 |  |
| 6 | 69.56946 | 93 | air |  |
| 7 | 718.53096 | 14 | 1.80518/25.5 |  |
| 8 | -124.22263 | 12.71 | air |  |
| 9 | infinity | 58.98 | air | stop |
| 10 | -60.81688 | 3 | 1.80518/25.5 |  |
| 11 | 134.68545 | 25.5 | 1.71300/53.9 |  |
| 12 | -58.81675 | 0.2 | air |  |
| 13 | 128.92691 | 22 | 1.67790/55.5 |  |
| 14 | -152.22962 | 0.2 | air |  |
| 15 | -717.64984 | 3.21 | 1.52540/56.3 | asphere |
| 16 | 1312.42964 | 20 | air | asphere |
| 17 | infinity | 71 | 1.51680/64.2 |  |
| 18 | infinity | 16.4962 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 200.354009 | -1.10832E-07 | 5.36294E-11 | 6.56798E-15 | 6.77723E-18 |
| 16 | 321.788587 | 3.54296E-07 | 2.12024E-11 | 2.91269E-14 | 5.6662E-18 |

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
- Focal length of the first group: printed -82.33, calculated -82.80.
- The table was read by an AI from the text of the patent and traced before it was taken.
