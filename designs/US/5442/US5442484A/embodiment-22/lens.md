# Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 22

- lens: US5442484A/embodiment-22
- source: US5442484A
- example: Embodiment 22, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 41.0
- f_number: 4.5
- half_field_deg: 42.79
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

- Object at a distance of 508.0743 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.79 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 809.71244 | 16.07 | 1.49154/57.8 | asphere |
| 2 | 809.71734 | 0.99 | air |  |
| 3 | 220.68091 | 17.06 | 1.69680/55.5 |  |
| 4 | 965.56137 | 0.2 | air |  |
| 5 | 1033.03613 | 5.08 | 1.61293/37.0 |  |
| 6 | 59.85684 | 18.67 | air |  |
| 7 | 162.7627 | 4.49 | 1.63854/55.4 |  |
| 8 | 61.41639 | 104.66 | air |  |
| 9 | 256.85666 | 30 | 1.80518/25.5 |  |
| 10 | -177.35439 | 1.63 | air |  |
| 11 | infinity | 67.56 | air | stop |
| 12 | -123.58094 | 12.08 | 1.80518/25.5 |  |
| 13 | 73.62199 | 22.25 | 1.72916/54.7 |  |
| 14 | -99.09597 | 0.2 | air |  |
| 15 | 858.68817 | 22.98 | 1.69680/55.5 |  |
| 16 | -212.31665 | 0.2 | air |  |
| 17 | 199.27482 | 21.65 | 1.69680/55.5 |  |
| 18 | infinity | 20 | air |  |
| 19 | infinity | 71 | 1.51680/64.2 |  |
| 20 | infinity | 16.56278 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 46.036429 | 1.03407E-07 | -2.301E-12 | -3.88917E-17 | 1.30263E-21 |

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
- Focal length of the first group: printed -72.15, calculated -72.58.
- The table was read by an AI from the text of the patent and traced before it was taken.
