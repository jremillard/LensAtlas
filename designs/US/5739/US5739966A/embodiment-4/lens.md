# Camera lens, 4 elements, 28.68 mm

- lens: US5739966A/embodiment-4
- source: US5739966A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 28.68
- f_number: not given
- half_field_deg: 21.4
- magnification: -1.13
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Imaging lens system". It has 4 elements
with spherical surfaces only. The focal length is 28.68 mm, with a half field of 21.4 degrees. It is
used at a magnification of -1.13.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 43.78364 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 21.4 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.3094 | 1.455 | 1.8169 / 46.62 | element 1 |
| 2 | -52.01903 | 0.2 | air |  |
| 3 | 10.88 | 3.2695 | 1.72916 / 54.68 | element 2 |
| 4 | 75.2911 | 0.7507 | air |  |
| 5 | infinity | 0.5675 | air | stop |
| 6 | -124.1421 | 3 | 1.75211 / 25.05 | element 3 |
| 7 | 7.8115 | 15.5 | air |  |
| 8 | 49.5563 | 3 | 1.6968 / 55.53 | element 4 |
| 9 | -46.8257 | 28.59764 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.68 | mm | 0.115 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.75 | mm | 0.0143 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated -3.78496). The
  patent means something else, or the number was misread.
- The patent prints the magnification -1.13 but no object distance. The object distance and the last
  thickness are calculated from it.
