# Camera lens, 4 elements, 254 mm, f/10

- lens: US4913535A/table-i
- source: US4913535A
- example: Table I, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 254
- f_number: 10
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Lockheed Missiles Space Company, Inc. from the patent "Apochromatic lens systems".
It has 4 elements with spherical surfaces only. The focal length is 254 mm at f/10.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 384.72618 | 1.524 | 1.52249 / 59.48 | element 1 |
| 2 | -1044.44292 | 0.0127 | air |  |
| 3 | 384.72618 | 1.524 | 1.52249 / 59.48 | element 2 |
| 4 | -1044.44292 | 0.03302 | 1.85044 / 17.35 | element 3 |
| 5 | 1044.44292 | 1.524 | 1.52249 / 59.48 | element 4 |
| 6 | -384.72618 | 251.84862 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 254 | mm | 1.3 | printed | lens table of Table I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives lengths in inches. They were multiplied by 25.4 here.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
