# Camera lens, 11 elements, 400 mm, f/2.8

- lens: US4732459A/embodiment-5
- source: US4732459A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 400
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Fast telephoto lens". It has 11 elements with
spherical surfaces only. The focal length is 400 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 366.543 | 15 | 1.49782 / 82.3 | element 1 |
| 2 | -644.512 | 0 | air |  |
| 3 | 213.552 | 21 | 1.49782 / 82.3 | element 2 |
| 4 | -441.81 | 5 | air |  |
| 5 | -394.853 | 4.8 | 1.7495 / 35.2 | element 3 |
| 6 | 432.18 | 1.3 | air |  |
| 7 | 156.381 | 14 | 1.49782 / 82.3 | element 4 |
| 8 | 1095.641 | 86.847 | air |  |
| 9 | -46400 | 7 | 1.7847 / 26.1 | element 5 |
| 10 | -139.436 | 2.5 | 1.6516 / 58.5 | element 6 |
| 11 | 128.33 | 10 | air |  |
| 12 | -172.383 | 3.5 | 1.5168 / 64.1 | element 7 |
| 13 | 104.035 | 18.449 | air |  |
| 14 | 487.163 | 1.5 | 1.67163 / 38.9 | element 8 |
| 15 | 98.542 | 10 | 1.59319 / 67.9 | element 9 |
| 16 | -100.861 | 25.5 | air |  |
| 17 | infinity | 2 | 1.5168 / 64.1 |  |
| 18 | infinity | 7.7 | air |  |
| 19 | -161.289 | 2.8 | 1.78797 / 47.5 | element 10 |
| 20 | -458.625 | 1 | air |  |
| 21 | 609.162 | 5.7 | 1.53172 / 49.1 | element 11 |
| 22 | -191.968 | 111.614113 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 400 | mm | 1.6 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 111.255 | mm | 0.445 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
