# Camera lens, 4 elements, 38.12 mm

- lens: US5739966A/embodiment-1
- source: US5739966A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 38.12
- f_number: not given
- half_field_deg: 16.4
- magnification: -0.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Imaging lens system". It has 4 elements
with spherical surfaces only. The focal length is 38.12 mm, with a half field of 16.4 degrees. It is
used at a magnification of -0.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 56.42082 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 16.4 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.9284 | 2.0561 | 1.75 / 25.14 | element 1 |
| 2 | -55.9452 | 0.064 | air |  |
| 3 | 11.0507 | 4.9894 | 1.6968 / 55.53 | element 2 |
| 4 | 88.7855 | 1.3142 | air |  |
| 5 | infinity | 1.2438 | air | stop |
| 6 | -49.3402 | 1.4845 | 1.8335 / 21 | element 3 |
| 7 | 8.4831 | 15 | air |  |
| 8 | 144.7648 | 3.0526 | 1.816 / 46.62 | element 4 |
| 9 | -24.6775 | 40.22411 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38.12 | mm | 0.152 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.88 | mm | 0.0191 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 5.91557). The
  patent means something else, or the number was misread.
- The patent prints the magnification -0.9 but no object distance. The object distance and the last
  thickness are calculated from it.
