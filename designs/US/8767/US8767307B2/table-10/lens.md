# Wide-angle lens, 5 elements, 1 mm, f/7.13

- lens: US8767307B2/table-10
- source: US8767307B2
- example: Table 10, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 7.13
- half_field_deg: 59.7
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Olympus Medical Systems Corp. from the patent "Objective optical system". It
has 5 elements and 2 aspheric surfaces. The focal length is 1 mm at f/7.13, with a half field of
59.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0162 | air | stop |
| 2 | infinity | 0.5824 | 1.77621 / 49.6 | element 1 |
| 3 | -1.0505 | 0.0194 | air |  |
| 4 | -2.4612 | 0.2588 | 1.69417 / 31.07 | element 2 |
| 5 | -1.9696 | 0.0194 | air | asphere |
| 6 | 5.0054 | 0.1294 | 1.93429 / 18.9 | element 3 |
| 7 | 1.5479 | 0.7026 | 1.73234 / 54.68 | element 4 |
| 8 | -1.0435 | 0.0194 | air |  |
| 9 | -1.8151 | 0.2135 | 1.53336 / 56 | element 5, asphere |
| 10 | 3.4045 | 0.1132 | air |  |
| 11 | infinity | 0.3883 | 1.51825 / 64.14 |  |
| 12 | infinity | 0.0647 | air |  |
| 13 | infinity | -0.108299 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -101.6619 | -3.5827E-03 | 8.1097E-01 | -2.2443E-01 |
| 9 | -4.6873 | 5.2855E-01 | -7.2987E-01 | 5.351E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.7 deg | 0.852 | mm | 0.017 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 0.834815). The
  patent means something else, or the number was misread.
