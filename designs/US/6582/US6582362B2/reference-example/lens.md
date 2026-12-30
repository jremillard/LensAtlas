# Endoscope objective, 10 elements, 1.06 to 2.17 mm, f/7.97 to 12.57

- lens: US6582362B2/reference-example
- source: US6582362B2
- example: Reference example in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.06 to 2.17
- f_number: 7.97 to 12.57
- half_field_deg: 65.55 to 17.65
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope that can look at tissue from very near. A lens group moves
to focus on the near object.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d9 | d13 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 1.06 | 10.6 | 7.97 | 65.55 | 0.16 | 2.67 | -0.0002321586 |
| 2 | 2.17 | 1.6 | 12.57 | 17.65 | 2.44 | 0.39 | -0.03828865 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3227 | 1.883 / 40.78 | element 1 |
| 2 | 1.0532 | 0.5275 | air |  |
| 3 | infinity | 0.3848 | 1.514 / 57 | plate |
| 4 | infinity | 0.7409 | air |  |
| 5 | -4.2301 | 0.3103 | 1.84666 / 23.78 | element 2 |
| 6 | 4.2301 | 0.633 | 1.51633 / 64.14 | element 3 |
| 7 | -1.5714 | 0.2172 | air |  |
| 8 | 4.0253 | 0.5275 | 1.6968 / 55.53 | element 4 |
| 9 | -4.0253 | d9 | air |  |
| 10 | infinity | 0.1446 | air | stop |
| 11 | -3.054 | 0.1862 | 1.6968 / 55.53 | element 5 |
| 12 | 1.415 | 0.4468 | 1.80518 / 25.42 | element 6 |
| 13 | 2.8039 | d13 | air |  |
| 14 | infinity | 0.8502 | 1.72916 / 54.68 | element 7 |
| 15 | -3.3221 | 0.1241 | air |  |
| 16 | 3.3221 | 0.8502 | 1.72916 / 54.68 | element 8 |
| 17 | infinity | 0.2023 | air |  |
| 18 | -9.2123 | 0.3103 | 1.84666 / 23.78 | element 9 |
| 19 | 2.2156 | 1.3033 | 1.6228 / 57.05 | element 10 |
| 20 | -13.87 | 0.1179 | air |  |
| 21 | infinity | 0.2482 | 1.51633 / 64.15 | plate |
| 22 | infinity | 3.0647 | air |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.06 | mm | 0.006 | printed | Reference example in text.md |
| f_2 | focal length | position 2 | 2.17 | mm | 0.006 | printed | Reference example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the image height is 1 mm.
- The index of surface 11 is printed as 0.1862, the thickness of the same line. Used here: 1.69680,
  the index of the other glass with the Abbe number 55.53. With it both printed focal lengths and
  both image positions follow.
- The heading of the table prints the shorter focal length as 1.6, the table itself as 1.06. The
  lens has 1.06.
- The table was read by an AI from the text of the patent and traced before it was taken.
