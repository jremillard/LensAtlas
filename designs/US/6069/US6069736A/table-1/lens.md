# Converter lens, 16 elements, 12.02 mm, f/1.6

- lens: US6069736A/table-1
- source: US6069736A
- example: Table 1, in text.md
- type: converter lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.02
- f_number: 1.6
- half_field_deg: 11.1
- wavelength_um: 0.5876
- reading: program

## Description

A converter lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Anti-vibration lens
attachment". It has 16 elements with spherical surfaces only. The focal length is 12.02 mm at f/1.6,
with a half field of 11.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.76 | 2.8 | 1.80518 / 25.4 | element 1 |
| 2 | 87.61 | 14.5 | 1.618 / 63.4 | element 2 |
| 3 | -685.601 | 0.2 | air |  |
| 4 | 92.459 | 8 | 1.497 / 81.6 | element 3 |
| 5 | 247.372 | 2 | air |  |
| 6 | 345.6 | 2 | 1.618 / 63.4 | element 4 |
| 7 | 51.954 | 4.8 | air |  |
| 8 | infinity | 6 | 1.84666 / 23.8 | element 5 |
| 9 | -76.291 | 2 | 1.72 / 43.7 | element 6 |
| 10 | -152.991 | 2 | air |  |
| 11 | -65.5 | 1.8 | 1.72916 / 54.7 | element 7 |
| 12 | 82 | 63.375 | air |  |
| 13 | -68 | 1.6 | 1.61772 / 49.8 | element 8 |
| 14 | 17.416 | 2.9 | 1.80518 / 25.4 | element 9 |
| 15 | 35.459 | 41.425 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | 1 | air |  |
| 18 | infinity | 3 | air | stop in the patent, stop |
| 19 | 123 | 3.5 | 1.804 / 46.6 | 18 in the patent, element 10 |
| 20 | -123 | 0.1 | air | 19 in the patent |
| 21 | 99 | 3.3 | 1.6968 / 55.5 | 20 in the patent, element 11 |
| 22 | -1154.546 | 0.1 | air | 21 in the patent |
| 23 | 61.697 | 7 | 1.48749 / 70.2 | 22 in the patent, element 12 |
| 24 | -51.212 | 1.5 | 1.80518 / 25.4 | 23 in the patent, element 13 |
| 25 | 200.755 | 0.1 | air | 24 in the patent |
| 26 | 26.525 | 4.8 | 1.497 / 81.6 | 25 in the patent, element 14 |
| 27 | 61.254 | 13.3 | air | 26 in the patent |
| 28 | 20.675 | 2.4 | 1.7495 / 35.3 | 27 in the patent, element 15 |
| 29 | 14 | 11 | air | 28 in the patent |
| 30 | 27.915 | 3.7 | 1.51633 / 64.1 | 29 in the patent, element 16 |
| 31 | -98.79 | 19.822516 | air | 30 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.02 | mm | 0.0481 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 19.82 | mm | 0.0793 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
