# Camera lens, 4 elements, 6.05 mm, f/2.8

- lens: US6043941A/embodiment-1
- source: US6043941A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.05
- f_number: 2.8
- half_field_deg: 30.2
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Image-forming lens having four lens
elements". It has 4 elements with spherical surfaces only. The focal length is 6.05 mm at f/2.8,
with a half field of 30.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.943 | 0.9 | 1.60661 / 42 | element 1 |
| 2 | 3.967 | 0.8 | air |  |
| 3 | infinity | 1.5 | 1.85504 / 23.6 | element 2 |
| 4 | -10.182 | 2.9 | air |  |
| 5 | infinity | 1.9 | air | stop |
| 6 | 46.772 | 2.1 | 1.80831 / 46.3 | element 3 |
| 7 | -4.149 | 0.3 | air |  |
| 8 | -3.488 | 0.6 | 1.85504 / 23.6 | element 4 |
| 9 | -5.134 | 0 | air |  |
| 10 | infinity | 4.2 | 1.51825 / 63.8 |  |
| 11 | infinity | 6.702203 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.05 | mm | 0.0242 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 9.41 | mm | 0.0376 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 9.46855). The
  patent means something else, or the number was misread.
