# Lens of an electronic camera with a finder branch, 4.23 mm, f/2.5, table 1

- lens: US6081374A/table-1
- source: US6081374A
- example: Embodiment 1, Table 1 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.23
- f_number: 2.5
- half_field_deg: 29.1
- wavelength_um: 0.5876
- reading: AI

## Description

The camera path of a system by Asahi (Pentax). Behind the objective a block of glass splits the
light: this path goes on to the sensor and its lenses make the image smaller, the other path goes to
an optical finder. The last plates cover the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.083 | 2.05 | 1.80518 / 25.4 | element 1 |
| 2 | -300 | 0.1 | air |  |
| 3 | 11.634 | 1 | 1.804 / 46.6 | element 2 |
| 4 | 5.249 | 2.29 | air |  |
| 5 | -10.075 | 0.8 | 1.7725 / 49.6 | element 3 |
| 6 | -496.238 | 10.45 | air |  |
| 7 | 5.637 | 1.2 | 1.72342 / 37.9 | element 4 |
| 8 | 25 | 0.3 | air |  |
| 9 | -9.26 | 0.8 | 1.69895 / 30.1 | element 5 |
| 10 | 7.04 | 0.64 | air |  |
| 11 | -57.15 | 1.1 | 1.6516 / 58.5 | element 6 |
| 12 | -8.873 | 0.1 | air |  |
| 13 | 11.525 | 1.8 | 1.58913 / 61.2 | element 7 |
| 14 | -9.471 | 0.8 | air |  |
| 15 | infinity | 5.8 | 1.51633 / 64.1 | element 8 |
| 16 | infinity | 0.8 | air |  |
| 17 | 11.891 | 2 | 1.7725 / 49.6 | element 9 |
| 18 | -11.891 | 0.11 | air |  |
| 19 | -9.471 | 0.8 | 1.84666 / 23.8 | element 10 |
| 20 | -165 | 0.4 | air |  |
| 21 | infinity | 1.2 | 1.51633 / 64.1 | element 11 |
| 22 | infinity | 1.37 | 1.49782 / 66.8 | element 12 |
| 23 | infinity | 0.1 | air |  |
| 24 | infinity | 0.75 | 1.51633 / 64.1 | element 13 |
| 25 | infinity | 1.19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.23 | mm | 0.0169 | printed | Embodiment 1, Table 1 in text.md |
| bf | paraxial focus from the last surface |  | 1.19 | mm | 0.03 | printed | Embodiment 1, Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The block of glass behind the objective is the beam splitter; the last plates are the filters and
  the cover of the sensor.
- The table prints 165.000 for the radius of surface 20. With -165.000 the printed focal length of
  the group (20.77), the focal length (4.23) and the image distance (1.19) follow; with the printed
  sign they are 25.66, 4.40 and 1.35.
- The table was read by an AI from the text of the patent and traced before it was taken.
