# Camera lens, 11 elements, 1 mm

- lens: US4061421A/embodiment-2
- source: US4061421A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Retrofocus type lens system having
ultra-wide angle of view". It has 11 elements with spherical surfaces only. The focal length is 1
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.05405 behind surface 13, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7817 | 0.2433 | 1.6516 / 58.7 | element 1 |
| 2 | 3.4447 | 0.0054 | air |  |
| 3 | 1.1695 | 0.0811 | 1.8061 / 40.9 | element 2 |
| 4 | 0.611 | 0.3103 | air |  |
| 5 | 1.8022 | 0.0541 | 1.8061 / 40.9 | element 3 |
| 6 | 0.7048 | 0.1854 | air |  |
| 7 | 7.2191 | 0.1768 | 1.78472 / 25.7 | element 4 |
| 8 | -10.3874 | 0.0054 | air |  |
| 9 | 1.1716 | 0.0541 | 1.66755 / 41.9 | element 5 |
| 10 | 0.6349 | 0.0746 | air |  |
| 11 | 1.3307 | 0.0811 | 1.757 / 47.9 | element 6 |
| 12 | 0.5316 | 0.614 | 1.64769 / 33.8 | element 7 |
| 13 | -0.8921 | 0.1081 | air |  |
| 14 | -2.2067 | 0.3563 | 1.7432 / 49.4 | element 8 |
| 15 | -0.8404 | 0.0811 | 1.80518 / 25.4 | element 9 |
| 16 | 3.2781 | 0.0438 | air |  |
| 17 | -1.9646 | 0.1351 | 1.618 / 63.4 | element 10 |
| 18 | -0.8301 | 0.0054 | air |  |
| 19 | -8.1453 | 0.1514 | 1.618 / 63.4 | element 11 |
| 20 | -1.1405 | 2.000147 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 5.35 | mm | 0.0428 | printed | lens table of Embodiment 2 in text.md |
| f_element4 | focal length of element 4 in air |  | 5.45 | mm | 0.0436 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.0154 | mm | 0.00806 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 2.00015). The
  patent means something else, or the number was misread.
- The back focus is printed with the same number as for embodiment 1, probably a mistake of the
  patent.
- Stop: the text says that it is between the sixth and the seventh lens component. The middle of the
  space is taken.
- The back focus is printed with the same number as for embodiment 1, probably a mistake of the
  patent.
