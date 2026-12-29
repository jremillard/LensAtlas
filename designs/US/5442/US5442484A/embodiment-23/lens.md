# Projection television lens with gap for a mirror, 40 mm F/4.5, embodiment 23

- lens: US5442484A/embodiment-23
- source: US5442484A
- example: Embodiment 23, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 40.0
- f_number: 4.5
- half_field_deg: 42.16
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

- Object at a distance of 498.4136 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.68905 | 22 | 1.69680/55.5 |  |
| 2 | 206.04152 | 0.2 | air |  |
| 3 | 110.37469 | 5 | 1.61293/37.0 |  |
| 4 | 53.37385 | 16.72 | air |  |
| 5 | 104.95392 | 4.03 | 1.52540/56.3 | asphere |
| 6 | 36.18085 | 107.92 | air | asphere |
| 7 | 438.02979 | 35 | 1.49154/57.8 | asphere |
| 8 | -73.74918 | 1 | air | asphere |
| 9 | infinity | 88.88 | air | stop |
| 10 | -259.71093 | 5.28 | 1.80518/25.5 |  |
| 11 | 77.08544 | 21.5 | 1.72916/54.7 |  |
| 12 | -130.52172 | 0.2 | air |  |
| 13 | 966.10879 | 7.5 | 1.69680/55.5 |  |
| 14 | -290.87101 | 0.2 | air |  |
| 15 | 192.38328 | 8 | 1.69680/55.5 |  |
| 16 | 8665.28884 | 20 | air |  |
| 17 | infinity | 71 | 1.51680/64.2 |  |
| 18 | infinity | 16.48306 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.768377 | 3.36042E-07 | -1.6769E-10 | -5.35577E-14 | 3.18776E-17 |
| 6 | -0.387362 | -7.71756E-07 | 3.11739E-10 | -1.08533E-12 | 2.39659E-16 |
| 7 | -221.366534 | -8.12804E-07 | 5.72113E-09 | -2.03842E-11 | 2.49052E-14 |
| 8 | 0.73206 | 1.77862E-07 | 1.19981E-09 | 1.68784E-12 | -2.51716E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.16 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. Its distance is calculated from the printed magnification 14.5, and so
  is the distance of the panel behind the last surface.
- The printed indices are those of the yellow d line; the printed focal lengths fit the green e
  line, so they are about 0.2 % (whole lens) and 0.6 % (first group) shorter than calculated.
- Focal length of the first group: printed -69.13, calculated -69.48.
- The patent does not print the F-number for this embodiment; F/4.5 is that of all the others.
- The table was read by an AI from the text of the patent and traced before it was taken.
