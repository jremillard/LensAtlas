# Camera lens, 3 elements, 6.27 mm, f/2.8

- lens: US5617255A/embodiment-2
- source: US5617255A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.27
- f_number: 2.8
- half_field_deg: 29.5
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Camera lens system". It has 3
elements with spherical surfaces only. The focal length is 6.27 mm at f/2.8, with a half field of
29.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at infinity.
- Stop: 0.1 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.277 | 5 | 1.80831 / 46.5 | element 1 |
| 2 | -6.55 | 0.1 | air |  |
| 3 | 9.236 | 2.83 | 1.77621 / 49.6 | element 2 |
| 4 | -4.001 | 0.55 | 1.85505 / 23.8 | element 3 |
| 5 | -18.805 | 3.8 | air |  |
| 6 | infinity | 4.3 | 1.51824 / 64 |  |
| 7 | infinity | 1.457763 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.27 | mm | 0.0251 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 8.17 | mm | 0.0327 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the indices for the e line.
- Stop: it lies inside the first lens.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 8.08999). The
  patent means something else, or the number was misread.
