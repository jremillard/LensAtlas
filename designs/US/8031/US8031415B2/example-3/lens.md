# Camera lens, 3 elements, 1.552 mm, f/2.8

- lens: US8031415B2/example-3
- source: US8031415B2
- example: Example 3, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.552
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device, portable
terminal, and method for manufacturing imaging lens". It has 3 elements and 3 aspheric surfaces. The
focal length is 1.552 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.237 | air | stop |
| 2 | 0.931 | 0.191 | 1.515 / 58.1 | element 1, asphere |
| 3 | infinity | 0.621 | 1.713 / 53.94 |  |
| 4 | infinity | 0.15 | 1.6363 / 23 | element 2 |
| 5 | -3.554 | 0.1 | air | asphere |
| 6 | -13.306 | 0.05 | 1.6363 / 23 | element 3, asphere |
| 7 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 8 | infinity | 0.1 | air |  |
| 9 | infinity | 0.2 | 1.5163 / 64.1 |  |
| 10 | infinity | 0.49 | air |  |
| 11 | infinity | -0.002905 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -3.14 | 4.74E-01 | -7.52E-01 | 3.57E+00 | -6.42E+00 |
| 5 | 38.1 | 2.33E-01 | 1.49E-01 | -4.41E+00 | 1.48E+01 |
| 6 | 587 | -2.1E-01 | -1.25E+00 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.552 | mm | 0.00621 | printed | lens table of Example 3 in text.md |
| ih | image height of the chief ray, magnitude | None deg | 0.88 | mm | 0.0176 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 0.0641058). The
  patent means something else, or the number was misread.
