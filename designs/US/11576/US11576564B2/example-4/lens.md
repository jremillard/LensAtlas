# Camera lens, 6 elements, 1 mm, f/3.04

- lens: US11576564B2/example-4
- source: US11576564B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.04
- half_field_deg: 40.25
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Objective optical system for endoscope". It
has 6 elements with spherical surfaces only. The focal length is 1 mm at f/3.04, with a half field
of 40.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 23.2124 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.25 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5803 | 1.88815 / 40.76 | element 1 |
| 2 | 1.5483 | 1.7183 | air |  |
| 3 | -4.418 | 1.7274 | 1.97189 / 17.47 | element 2 |
| 4 | -5.2414 | 0.4642 | air |  |
| 5 | infinity | 0.9285 | 1.49557 / 75 |  |
| 6 | infinity | 0.0696 | air |  |
| 7 | infinity | 0.4178 | air | stop |
| 8 | 9.5965 | 2.1113 | 1.76167 / 27.51 | element 3 |
| 9 | -5.1377 | 0.6151 | air |  |
| 10 | 8.8656 | 1.5088 | 1.77621 / 49.6 | element 4 |
| 11 | -2.4939 | 0.6964 | 1.97189 / 17.47 | element 5 |
| 12 | -21.844 | 0.6107 | air |  |
| 13 | 3.143 | 3.0176 | 1.51825 / 64.14 | element 6 |
| 14 | infinity | 0.0232 | 1.515 / 64 |  |
| 15 | infinity | 0.8124 | 1.507 / 63.26 |  |
| 16 | infinity | 0.002978 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.25 deg | 0.996 | mm | 0.0199 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 0.648314). The patent means something else, or the number was misread.
