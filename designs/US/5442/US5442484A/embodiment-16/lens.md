# Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 16

- lens: US5442484A/embodiment-16
- source: US5442484A
- example: Embodiment 16, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 41.0
- f_number: 4.5
- half_field_deg: 43.35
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

- Object at a distance of 518.1792 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 257.41023 | 12.84 | 1.69680/55.5 |  |
| 2 | 1130.80334 | 0.1 | air |  |
| 3 | 179.27669 | 2.8 | 1.61293/37.0 |  |
| 4 | 61.14283 | 20.93 | air |  |
| 5 | 318.65098 | 2.8 | 1.63854/55.4 |  |
| 6 | 70.92954 | 95 | air |  |
| 7 | 615.0236 | 8 | 1.80518/25.5 |  |
| 8 | -133.53002 | 14.15 | air |  |
| 9 | infinity | 61.07 | air | stop |
| 10 | -60.41649 | 2.8 | 1.80518/25.5 |  |
| 11 | 149.20663 | 22.88 | 1.71300/53.9 |  |
| 12 | -58.65602 | 0.1 | air |  |
| 13 | 128.37404 | 19.03 | 1.67790/55.5 |  |
| 14 | -152.80432 | 0.1 | air |  |
| 15 | -722.06424 | 3 | 1.49154/57.8 | asphere |
| 16 | -6019.57696 | 20 | air | asphere |
| 17 | infinity | 71 | 1.51680/64.2 |  |
| 18 | infinity | 16.48932 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 199.700459 | -9.63286E-08 | 4.70225E-11 | 6.68325E-15 | 7.36259E-18 |
| 16 | -1000 | 3.33081E-07 | 3.43574E-11 | 2.93414E-14 | 4.49826E-18 |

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
- Focal length of the first group: printed -84.86, calculated -85.35.
- The table was read by an AI from the text of the patent and traced before it was taken.
