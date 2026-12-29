# Camera lens, 8 elements, 13.4 mm, f/1.4

- lens: US4856881A/example-8
- source: US4856881A
- example: Example 8, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.4
- f_number: 1.4
- half_field_deg: 22.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens of long back focal
length". It has 8 elements with spherical surfaces only. The focal length is 13.4 mm at f/1.4, with
a half field of 22.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.49 | 3.2 | 1.80518 / 25.4 | element 1 |
| 2 | 629.32 | 0.15 | air |  |
| 3 | 32.7 | 1.9 | 1.804 / 46.6 | element 2 |
| 4 | 10.93 | 10.42 | air |  |
| 5 | -114 | 1.8 | 1.51633 / 64.1 | element 3 |
| 6 | 13.98 | 4.2 | 1.7725 / 49.6 | element 4 |
| 7 | 45.89 | 27.23 | air |  |
| 8 | infinity | 2.8 | air | stop |
| 9 | -280.01 | 3.8 | 1.7725 / 49.6 | element 5 |
| 10 | -40 | 0.15 | air |  |
| 11 | 59.76 | 6 | 1.60311 / 60.7 | element 6 |
| 12 | -21.58 | 1.9 | 1.84666 / 23.9 | element 7 |
| 13 | -88.35 | 4.5 | air |  |
| 14 | 44.45 | 3.6 | 1.7725 / 49.6 | element 8 |
| 15 | -127.98 | 14 | air |  |
| 16 | infinity | 5.4 | 1.51633 / 64.1 |  |
| 17 | infinity | 8.811751 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.4 | mm | 0.0536 | printed | lens table of Example 8 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 23.69 | mm | 0.0948 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 26.373). The
  patent means something else, or the number was misread.
