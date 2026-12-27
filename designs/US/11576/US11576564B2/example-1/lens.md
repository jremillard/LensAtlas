# Camera lens, 6 elements, 1 mm, f/2.99

- lens: US11576564B2/example-1
- source: US11576564B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.99
- half_field_deg: 40.3
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Objective optical system for endoscope". It
has 6 elements with spherical surfaces only. The focal length is 1 mm at f/2.99, with a half field
of 40.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 23.2569 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.3025 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5814 | 1.88815 / 40.76 | element 1 |
| 2 | 1.5512 | 1.628 | air |  |
| 3 | -4.3467 | 1.7675 | 1.93429 / 18.9 | element 2 |
| 4 | -4.3467 | 0.9303 | air |  |
| 5 | infinity | 0.9303 | 1.49557 / 75 |  |
| 6 | infinity | 0.0698 | air |  |
| 7 | infinity | 0.4884 | air | stop |
| 8 | 8.712 | 2.4187 | 1.70442 / 30.13 | element 3 |
| 9 | -5.6212 | 0.3023 | air |  |
| 10 | 8.3027 | 1.535 | 1.73234 / 54.68 | element 4 |
| 11 | -2.935 | 0.5582 | 1.97189 / 17.47 | element 5 |
| 12 | -22.1755 | 0.6326 | air |  |
| 13 | 3.149 | 3.0234 | 1.51825 / 64.14 | element 6 |
| 14 | infinity | 0.0233 | 1.515 / 64 |  |
| 15 | infinity | 0.814 | 1.507 / 63.26 |  |
| 16 | infinity | 0.003047 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.3025 deg | 0.998 | mm | 0.02 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 0.649245). The patent means something else, or the number was misread.
