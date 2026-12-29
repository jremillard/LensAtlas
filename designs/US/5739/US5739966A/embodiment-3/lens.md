# Camera lens, 4 elements, 32.97 mm

- lens: US5739966A/embodiment-3
- source: US5739966A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 32.97
- f_number: not given
- half_field_deg: 18.8
- magnification: -0.99
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Imaging lens system". It has 4 elements
with spherical surfaces only. The focal length is 32.97 mm, with a half field of 18.8 degrees. It is
used at a magnification of -0.99.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 56.2627 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 18.8 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.1139 | 3.5123 | 1.755 / 52.33 | element 1 |
| 2 | -60.9863 | 0.2 | air |  |
| 3 | 12.0198 | 4.6382 | 1.6968 / 55.53 | element 2 |
| 4 | 61.7225 | 1.5685 | air |  |
| 5 | infinity | 1.3542 | air | stop |
| 6 | -79.2331 | 1.0834 | 1.75211 / 25.05 | element 3 |
| 7 | 9.5173 | 12 | air |  |
| 8 | 51.6409 | 4.7971 | 1.72 / 41.98 | element 4 |
| 9 | -42.4369 | 36.83529 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.97 | mm | 0.132 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.2 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 4.19856). The
  patent means something else, or the number was misread.
- The patent prints the magnification -0.99 but no object distance. The object distance and the last
  thickness are calculated from it.
