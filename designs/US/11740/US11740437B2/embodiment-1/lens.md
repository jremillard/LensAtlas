# Camera lens, 5 elements, 5.8 mm

- lens: US11740437B2/embodiment-1
- source: US11740437B2
- example: Embodiment 1, TABLE-US-00019 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.8
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens". It has 5 elements
with spherical surfaces only. The focal length is 5.8 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0968 | 0.6555 | 1.45 / 31.2 | element 1 |
| 2 | 4.2665 | 0.168 | air |  |
| 3 | infinity | -0.1379 | air | stop in the patent, stop |
| 4 | 1.7183 | 0.6107 | 1.5 / 30.7 | 3 in the patent, element 2 |
| 5 | 3.7531 | 0.2519 | air | 4 in the patent |
| 6 | -2.5108 | 0.463 | 1.71 / 19 | 5 in the patent, element 3 |
| 7 | -2.6876 | 0.03 | air | 6 in the patent |
| 8 | 6.1828 | 0.23 | 1.7 / 19 | 7 in the patent, element 4 |
| 9 | 2.996 | 2.2511 | air | 8 in the patent |
| 10 | -6.2247 | 0.4213 | 1.62 / 24.6 | 9 in the patent, element 5 |
| 11 | 9.2328 | 0.2747 | air | 10 in the patent |
| 12 | infinity | 0.11 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.1841 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.8 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.38 | mm | 0.067 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.77 | mm | 0.0462 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 599.72 | mm | 4.8 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.48 | mm | 0.0678 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.85 | mm | 0.0468 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated 615.57),
  `f_element4` (calculated -8.55808), `f_element5` (calculated -5.93491). The patent means something
  else, or the number was misread.
