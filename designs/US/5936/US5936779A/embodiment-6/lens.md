# Camera lens, 11 elements, 44.95 mm, f/2.8

- lens: US5936779A/embodiment-6
- source: US5936779A
- example: Embodiment 6 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 44.95
- f_number: 2.8
- half_field_deg: 15.38
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Lens system". It has 11 elements with
spherical surfaces only. The focal length is 44.95 mm at f/2.8, with a half field of 15.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.38 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1375.2494 | 3.926 | 1.73234 / 54.68 | element 1 |
| 2 | -64.881 | 0.15 | air |  |
| 3 | 24.1112 | 4.5 | 1.48915 / 70.2 | element 2 |
| 4 | 15.7678 | 4.796 | air |  |
| 5 | -25.4624 | 3.871 | 1.67158 / 33.04 | element 3 |
| 6 | 33.7979 | 3.712 | air |  |
| 7 | 40.242 | 3.5 | 1.85504 / 23.78 | element 4 |
| 8 | -48.6363 | 1.256 | air |  |
| 9 | infinity | 4.141 | air | stop |
| 10 | -28.8331 | 7.567 | 1.48915 / 70.2 | element 5 |
| 11 | -14.4272 | 4.14 | 1.63004 / 35.7 | element 6 |
| 12 | -23.0141 | 9.019 | air |  |
| 13 | -29.3072 | 3.65 | 1.80642 / 34.97 | element 7 |
| 14 | 65.4608 | 8.666 | 1.48915 / 70.2 | element 8 |
| 15 | -28.5943 | 11.509 | air |  |
| 16 | 144.8802 | 10.147 | 1.48915 / 70.2 | element 9 |
| 17 | -29.063 | 2 | 1.58566 / 46.33 | element 10 |
| 18 | -49.0875 | 1.5 | air |  |
| 19 | 70.6074 | 4 | 1.48915 / 70.2 | element 11 |
| 20 | -880.8777 | 1.8 | air |  |
| 21 | infinity | 2 | 1.51825 / 64.15 | glass block |
| 22 | infinity | 2 | air |  |
| 23 | infinity | 18 | 1.51825 / 64.15 | glass block |
| 24 | infinity | 4 | air |  |
| 25 | infinity | 55 | 1.58566 / 46.33 | glass block |
| 26 | infinity | 1 | air |  |
| 27 | infinity | 10 | 1.51825 / 64.15 | glass block |
| 28 | infinity | 1.136832 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.95 | mm | 0.18 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last glass block is the prism or filter in front of the picture; everything is listed as plane
  plates.
- Space 18 is printed as "-1.500"; it is 1.500.
- The table was read by an AI from the text of the patent and traced before it was taken.
