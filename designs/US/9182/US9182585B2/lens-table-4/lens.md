# Endoscope objective, 6 elements, 1 mm

- lens: US9182585B2/lens-table-4
- source: US9182585B2
- example: Lens table 4, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.326
- half_field_deg: 70.35
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Endoscope objective lens". It has 6
elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 24 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5174 | 1.883 / 40.76 | element 1 |
| 2 | 1.0649 | 0.5156 | air |  |
| 3 | infinity | 0.1203 | air |  |
| 4 | -7.2757 | 1.0012 | 1.92286 / 18.9 | element 2 |
| 5 | -3.2252 | 0.5821 | air |  |
| 6 | -5.6126 | 0.2546 | 1.92286 / 18.9 | element 3 |
| 7 | -6.4197 | 0.0647 | air |  |
| 8 | infinity | 0.7736 | air | stop |
| 9 | 23.1334 | 0.6333 | 1.883 / 40.76 | element 4 |
| 10 | -2.6059 | 0.0569 | air |  |
| 11 | 4.3225 | 0.9048 | 1.6516 / 58.55 | element 5 |
| 12 | -1.6704 | 0.3881 | 1.92286 / 18.9 | element 6 |
| 13 | -6.5845 | 0.1294 | air |  |
| 14 | infinity | 0.401 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.7783 | air |  |
| 16 | infinity | 0.7761 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.0129 | 1.513 / 63.01 |  |
| 18 | infinity | 0.7761 | 1.506 / 60 |  |
| 19 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Corrected:** the calculated image distance was -0.040242 here. The narrow beam on the axis meets at 0;
  two separate calculations agree on this.
