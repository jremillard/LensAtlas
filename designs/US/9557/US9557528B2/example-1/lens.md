# Camera lens, 5 elements, 4.23 mm

- lens: US9557528B2/example-1
- source: US9557528B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.23
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta, Inc. from the patent "Image pickup lens and image pickup device".
It has 5 elements and one aspheric surface. The focal length is 4.23 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.11 | air | stop |
| 2 | 1.884 | 0.51 | 1.5447 / 56.2 | element 1, asphere |
| 3 | -45.319 | 0.06 | air |  |
| 4 | 8.277 | 0.23 | 1.6347 / 23.9 | element 2 |
| 5 | 2.311 | 0.41 | air |  |
| 6 | 7.49 | 0.56 | 1.5447 / 56.2 | element 3 |
| 7 | infinity | 0.48 | air |  |
| 8 | -15.081 | 0.48 | 1.5447 / 56.2 | element 4 |
| 9 | -2.721 | 1.12 | air |  |
| 10 | -2.998 | 0.54 | 1.5305 / 55.7 | element 5 |
| 11 | 11.833 | 0.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A14 |
|---|---|---|
| 2 | 0 | -6.5602E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.23 | mm | 0.0169 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.64 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.655908). The patent means something else, or the number was misread.
