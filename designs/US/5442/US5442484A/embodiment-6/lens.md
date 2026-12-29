# Projection television lens with gap for a mirror, 24 mm F/4.5, embodiment 6

- lens: US5442484A/embodiment-6
- source: US5442484A
- example: Embodiment 6, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 24.0
- f_number: 4.5
- half_field_deg: 43.15
- magnification: -0.04255
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a rear projection television with liquid crystal panels, by Mitsubishi Electric. There is
a long gap between the front group and the rest, so that a mirror fits inside the lens and folds the
light path: the set becomes thin. The lens looks at the panel straight on (telecentric), through a
glass block that stands for the prisms that join red, green and blue.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.

## System

- Object at a distance of 517.861 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.71183 | 12 | 1.69980/55.5 |  |
| 2 | 897.73287 | 0.2 | air |  |
| 3 | 131.74787 | 3 | 1.61686/37.0 |  |
| 4 | 33.61126 | 11.25 | air |  |
| 5 | 121.1311 | 3 | 1.64129/55.5 |  |
| 6 | 32.31767 | 55.49 | air |  |
| 7 | 148.79356 | 10 | 1.81264/25.5 |  |
| 8 | -96.99648 | 1 | air |  |
| 9 | infinity | 35.81 | air | stop |
| 10 | -73.31168 | 3.03 | 1.81264/25.5 |  |
| 11 | 39.37385 | 18 | 1.73234/54.7 |  |
| 12 | -61.2833 | 0.2 | air |  |
| 13 | 297.62443 | 6.07 | 1.69980/55.5 |  |
| 14 | -170.03076 | 0.2 | air |  |
| 15 | 87.18402 | 7.64 | 1.69980/55.5 |  |
| 16 | infinity | 5 | air |  |
| 17 | infinity | 51 | 1.51872/64.2 |  |
| 18 | infinity | 10.99914 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.096 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. Its distance is calculated from the printed magnification 23.5, and so
  is the distance of the panel behind the last surface.
- Wavelength: the patent does not say it. The indices are those of the green e line (546.1 nm), for
  example 1.51872 for BK7.
- Focal length of the first group: printed -42.38, calculated -42.39.
- The table was read by an AI from the text of the patent and traced before it was taken.
