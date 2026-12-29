# Camera lens, 3 elements, 100 mm

- lens: US6297916B1/embodiment-1
- source: US6297916B1
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens for interferometric
device". It has 3 elements with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.1144 | 6.66622 | 1.62005 / 36.3 | element 1 |
| 2 | -25.4246 | 2.66645 | air |  |
| 3 | 102.9098 | 4.09814 | 1.51633 / 64.1 | element 2 |
| 4 | -64.8976 | 2.29848 | air |  |
| 5 | -41.8814 | 3.49608 | 1.62005 / 36.3 | element 3 |
| 6 | -58.7888 | 106.29159 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| f_element1 | focal length of element 1 in air |  | 4103.09 | mm | 32.8 | printed | lens table of Embodiment 1 in text.md |
| f_element2 | focal length of element 2 in air |  | 77.98 | mm | 0.624 | printed | lens table of Embodiment 1 in text.md |
| f_element3 | focal length of element 3 in air |  | -256.41 | mm | 2.05 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element1` (calculated
  3929.52). The patent means something else, or the number was misread.
