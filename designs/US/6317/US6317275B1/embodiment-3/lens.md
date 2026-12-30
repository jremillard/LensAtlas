# Camera lens, 8 elements, 148.5 mm, f/2.8

- lens: US6317275B1/embodiment-3
- source: US6317275B1
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 148.5
- f_number: 2.8
- half_field_deg: 13.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Internal focusing telephoto
lens". It has 8 elements with spherical surfaces only. The focal length is 148.5 mm at f/2.8, with a
half field of 13.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 162.221 | 5.74 | 1.62041 / 60.3 | element 1 |
| 2 | 2466.331 | 0.2 | air |  |
| 3 | 61.201 | 8.19 | 1.618 / 63.4 | element 2 |
| 4 | 192.485 | 0.2 | air |  |
| 5 | 39.808 | 8.99 | 1.618 / 63.4 | element 3 |
| 6 | 137.613 | 0.3 | air |  |
| 7 | 158.446 | 3.45 | 1.64769 / 33.8 | element 4 |
| 8 | 29.868 | 9.81 | air |  |
| 9 | 1802.167 | 2.38 | 1.80518 / 25.4 | element 5 |
| 10 | -459.541 | 3 | 1.55149 / 55.3 | element 6 |
| 11 | 51.492 | 20.81 | air |  |
| 12 | -73.805 | 7 | 1.48749 / 70.3 | element 7 |
| 13 | -59.292 | 16.08 | air |  |
| 14 | 73.208 | 5 | 1.48749 / 70.3 | element 8 |
| 15 | 603.553 | 67.676634 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 148.5 | mm | 0.594 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 67.72 | mm | 0.271 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
