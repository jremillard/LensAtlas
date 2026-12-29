# Camera lens, 8 elements, 13.3 mm, f/1.4

- lens: US4856881A/example-4
- source: US4856881A
- example: Example 4, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.3
- f_number: 1.4
- half_field_deg: 22.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens of long back focal
length". It has 8 elements with spherical surfaces only. The focal length is 13.3 mm at f/1.4, with
a half field of 22.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.32 | 3.7 | 1.80518 / 25.4 | element 1 |
| 2 | -238.43 | 0.15 | air |  |
| 3 | 40.86 | 1.9 | 1.804 / 46.6 | element 2 |
| 4 | 14.96 | 15.93 | air |  |
| 5 | -12.5 | 3.35 | 1.51633 / 64.1 | element 3 |
| 6 | -26.48 | 17.23 | air |  |
| 7 | infinity | 2.7 | air | stop |
| 8 | 318.39 | 4.4 | 1.7859 / 44.2 | element 4 |
| 9 | -50.46 | 0.15 | air |  |
| 10 | 20.84 | 4.3 | 1.713 / 53.8 | element 5 |
| 11 | 109.22 | 1.7 | 1.84666 / 23.9 | element 6 |
| 12 | 17.33 | 2.7 | air |  |
| 13 | 346.12 | 3.5 | 1.60311 / 60.7 | element 7 |
| 14 | -44.83 | 0.15 | air |  |
| 15 | 19.33 | 3.7 | 1.60311 / 60.7 | element 8 |
| 16 | -4045.33 | 14 | air |  |
| 17 | infinity | 5.4 | 1.51633 / 64.1 |  |
| 18 | infinity | 6.1179 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.3 | mm | 0.0532 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface with power |  | 24.61 | mm | 0.0984 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 25.5179). The
  patent means something else, or the number was misread.
