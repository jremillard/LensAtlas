# Camera lens, 4 elements, 31.81 mm

- lens: US5739966A/embodiment-5
- source: US5739966A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.81
- f_number: not given
- half_field_deg: 19.48
- magnification: -0.98
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Imaging lens system". It has 4 elements
with spherical surfaces only. The focal length is 31.81 mm, with a half field of 19.48 degrees. It
is used at a magnification of -0.98.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 54.85704 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 19.48 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.2209 | 2 | 1.6968 / 55.53 | element 1 |
| 2 | -45.1282 | 0.2 | air |  |
| 3 | 10.7905 | 3.6373 | 1.6968 / 55.53 | element 2 |
| 4 | 37.0462 | 1.5 | air |  |
| 5 | infinity | 1.5 | air | stop |
| 6 | -144.7681 | 0.957 | 1.78472 / 25.68 | element 3 |
| 7 | 8.5811 | 14.0804 | air |  |
| 8 | 56.5472 | 2.5 | 1.8061 / 40.95 | element 4 |
| 9 | -51.9329 | 32.53495 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.81 | mm | 0.127 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.36621). The
  patent means something else, or the number was misread.
- The patent prints the magnification -0.98 but no object distance. The object distance and the last
  thickness are calculated from it.
