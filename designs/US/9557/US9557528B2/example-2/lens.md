# Camera lens, 5 elements, 3.77 mm

- lens: US9557528B2/example-2
- source: US9557528B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.77
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta, Inc. from the patent "Image pickup lens and image pickup device".
It has 5 elements and 2 aspheric surfaces. The focal length is 3.77 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 2.246 | 0.79 | 1.5447 / 56.2 | element 1, asphere |
| 3 | -12.11 | 0.01 | air |  |
| 4 | infinity | 0.09 | air | stop |
| 5 | 34.556 | 0.3 | 1.632 / 23.4 | element 2, asphere |
| 6 | 3.139 | 0.25 | air |  |
| 7 | 6.535 | 0.54 | 1.5447 / 56.2 | element 3 |
| 8 | -12.582 | 0.57 | air |  |
| 9 | -3.876 | 0.49 | 1.5447 / 56.2 | element 4 |
| 10 | -1.471 | 0.17 | air |  |
| 11 | 9.065 | 0.51 | 1.5447 / 56.2 | element 5 |
| 12 | 1.755 | 0.37 | air |  |
| 13 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 14 | infinity | 0.77 | air | to the image |

Materials are index / Abbe number.

| surface | K | A14 |
|---|---|---|
| 2 | 0 | 3E+00 |
| 5 | 0 | 1.0313E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.77 | mm | 0.0151 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.78 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.769396). The patent means something else, or the number was misread.
