# Camera lens, 6 elements, 1 mm, f/3.04

- lens: US11576564B2/example-6
- source: US11576564B2
- example: Example 6, TABLE-US-00006 in text.md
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

- Object at a distance of 22.9341 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.2485 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5734 | 1.88815 / 40.76 | element 1 |
| 2 | 1.5297 | 2.4139 | air |  |
| 3 | -4.3408 | 1.8806 | 1.97189 / 17.47 | element 2 |
| 4 | -5.0674 | 0.344 | air |  |
| 5 | infinity | 0.0688 | air | stop |
| 6 | infinity | 0 | air |  |
| 7 | 10.0719 | 2.0182 | 1.70442 / 30.13 | element 3 |
| 8 | -5.3424 | 0.2225 | air |  |
| 9 | infinity | 0.9174 | 1.49557 / 75 |  |
| 10 | infinity | 0.2293 | air |  |
| 11 | 8.1047 | 1.5753 | 1.77621 / 49.6 | element 4 |
| 12 | -2.5801 | 0.688 | 1.97189 / 17.47 | element 5 |
| 13 | -18.6603 | 0.6026 | air |  |
| 14 | 3.0319 | 2.9814 | 1.51825 / 64.14 | element 6 |
| 15 | infinity | 0.0229 | 1.515 / 64 |  |
| 16 | infinity | 0.8027 | 1.507 / 63.26 |  |
| 17 | infinity | 0.003449 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.2485 deg | 0.984 | mm | 0.0197 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 0.645258). The patent means something else, or the number was misread.
