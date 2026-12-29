# Camera lens, 4 elements, 39.61 mm

- lens: US5739966A/embodiment-2
- source: US5739966A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 39.61
- f_number: not given
- half_field_deg: 15.9
- magnification: -0.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Imaging lens system". It has 4 elements
with spherical surfaces only. The focal length is 39.61 mm, with a half field of 15.9 degrees. It is
used at a magnification of -0.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 68.4384 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 15.9 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.7186 | 2.0651 | 1.78472 / 25.68 | element 1 |
| 2 | -122.1755 | 0.2 | air |  |
| 3 | 12.4081 | 4.9894 | 1.6968 / 55.53 | element 2 |
| 4 | 219.547 | 1.3142 | air |  |
| 5 | infinity | 1.2438 | air | stop |
| 6 | -54.2828 | 1.4845 | 1.8335 / 21 | element 3 |
| 7 | 9.7881 | 16 | air |  |
| 8 | 87.12 | 3.0526 | 1.7725 / 49.6 | element 4 |
| 9 | -31.8795 | 39.406 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.61 | mm | 0.158 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.75 | mm | 0.0198 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 7.7186). The
  patent means something else, or the number was misread.
- The patent prints the magnification -0.8 but no object distance. The object distance and the last
  thickness are calculated from it.
