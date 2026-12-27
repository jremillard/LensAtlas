# Camera lens, 6 elements, 1 mm, f/3.05

- lens: US11576564B2/example-2
- source: US11576564B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.05
- half_field_deg: 40.14
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Objective optical system for endoscope". It
has 6 elements with spherical surfaces only. The focal length is 1 mm at f/3.05, with a half field
of 40.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 23.3425 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.138 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5836 | 1.88815 / 40.76 | element 1 |
| 2 | 1.699 | 1.1513 | air |  |
| 3 | -3.99 | 1.8086 | 1.93429 / 18.9 | element 2 |
| 4 | -4.6051 | 1.2726 | air |  |
| 5 | infinity | 0.9337 | 1.49557 / 75 |  |
| 6 | infinity | 1.2726 | air |  |
| 7 | infinity | 0.07 | air | stop |
| 8 | infinity | 0 | air |  |
| 9 | 9.1795 | 1.9518 | 1.80642 / 34.97 | element 3 |
| 10 | -7.3019 | 0.9682 | air |  |
| 11 | 7.059 | 1.6605 | 1.73234 / 54.68 | element 4 |
| 12 | -3.1987 | 0.7417 | 1.97189 / 17.47 | element 5 |
| 13 | -23.4257 | 0.6491 | air |  |
| 14 | 2.9461 | 2.5677 | 1.51825 / 64.14 | element 6 |
| 15 | infinity | 0.0233 | 1.515 / 64 |  |
| 16 | infinity | 0.817 | 1.507 / 63.26 |  |
| 17 | infinity | 0.013442 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.138 deg | 1.001 | mm | 0.02 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 0.647849). The patent means something else, or the number was misread.
