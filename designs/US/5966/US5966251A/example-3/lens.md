# Camera lens, 4 elements, 7 mm, f/2.85

- lens: US5966251A/example-3
- source: US5966251A
- example: Example 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7
- f_number: 2.85
- half_field_deg: 18.7
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 4 elements with
spherical surfaces only. The focal length is 7 mm at f/2.85, with a half field of 18.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.3 | air | stop |
| 2 | 4.666 | 2.7 | 1.80831 / 46.3 | element 1 |
| 3 | -4.578 | 0.1 | air |  |
| 4 | -3.922 | 0.6 | 1.65222 / 33.6 | element 2 |
| 5 | 3.2 | 0.2 | air |  |
| 6 | 6.374 | 2.3 | 1.83962 / 42.7 | element 3 |
| 7 | -15 | 0.3 | air |  |
| 8 | -4.117 | 0.6 | 1.55098 / 45.5 | element 4 |
| 9 | -5.903 | 0.1 | air |  |
| 10 | infinity | 1 | 1.51825 / 63.8 |  |
| 11 | infinity | 1.814332 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.66 | mm | 0.0106 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 2.57299). The
  patent means something else, or the number was misread.
