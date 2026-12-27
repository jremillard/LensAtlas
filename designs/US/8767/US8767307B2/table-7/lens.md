# Wide-angle lens, 5 elements, 1 mm, f/7.1

- lens: US8767307B2/table-7
- source: US8767307B2
- example: Table 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 7.1
- half_field_deg: 67.3
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Olympus Medical Systems Corp. from the patent "Objective optical system". It
has 5 elements with spherical surfaces only. The focal length is 1 mm at f/7.1, with a half field of
67.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2885 | 1.51825 / 64.14 |  |
| 2 | infinity | 0 | air |  |
| 3 | infinity | 0.0606 | air | stop |
| 4 | -0.6889 | 0.4743 | 1.53336 / 56 | element 1 |
| 5 | -0.5236 | 0.0216 | air |  |
| 6 | -5.0892 | 0.5172 | 1.53336 / 56 | element 2 |
| 7 | -1.5171 | 0.0216 | air |  |
| 8 | 15.8237 | 0.6654 | 1.73234 / 54.68 | element 3 |
| 9 | -1.1797 | 0.1443 | 1.93429 / 18.9 | element 4 |
| 10 | -1.8042 | 0.0216 | air |  |
| 11 | 7.1895 | 0.3607 | 1.53336 / 56 | element 5 |
| 12 | 2.4561 | 0.1918 | air |  |
| 13 | infinity | 0.4328 | 1.51825 / 64.14 |  |
| 14 | infinity | 0.0721 | air |  |
| 15 | infinity | -0.095215 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 67.3 deg | 0.949 | mm | 0.019 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 1.04232). The patent means something else, or the number was misread.
