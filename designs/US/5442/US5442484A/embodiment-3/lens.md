# Projection television lens with gap for a mirror, 25.01 mm F/4.5, embodiment 3

- lens: US5442484A/embodiment-3
- source: US5442484A
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 25.01
- f_number: 4.5
- half_field_deg: 40.64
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

- Object at a distance of 549.9681 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.64 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.4779 | 8.9 | 1.69980/55.5 |  |
| 2 | -9528.73 | 0.1 | air |  |
| 3 | 166.98639 | 3 | 1.61686/37.0 |  |
| 4 | 29.32481 | 6.68 | air |  |
| 5 | 77.99256 | 3 | 1.64129/55.5 |  |
| 6 | 30.44297 | 53.83 | air |  |
| 7 | 442.15849 | 4.1 | 1.81264/25.5 |  |
| 8 | -68.70715 | 45.61 | air | stop |
| 9 | -101.08267 | 2.57 | 1.81264/25.5 |  |
| 10 | 40.44856 | 13.71 | 1.73234/54.7 |  |
| 11 | -61.0705 | 0.1 | air |  |
| 12 | 409.67064 | 4.96 | 1.69980/55.5 |  |
| 13 | -163.35741 | 0.1 | air |  |
| 14 | 95.94786 | 7.84 | 1.69980/55.5 |  |
| 15 | 688.5744 | 5 | air |  |
| 16 | infinity | 51 | 1.51872/64.2 |  |
| 17 | infinity | 10.91568 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.01 | mm | 0.1 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. Its distance is calculated from the printed magnification 23.5, and so
  is the distance of the panel behind the last surface.
- Wavelength: the patent does not say it. The indices are those of the green e line (546.1 nm), for
  example 1.51872 for BK7.
- Stop: the letters AST stand on the line of surface 8, the last surface of the second group.
- Focal length of the first group: printed -39.74, calculated -39.74.
- The table was read by an AI from the text of the patent and traced before it was taken.
