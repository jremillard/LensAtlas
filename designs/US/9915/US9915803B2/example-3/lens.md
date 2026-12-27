# Camera lens, 7 elements, 1 mm, f/2.88

- lens: US9915803B2/example-3
- source: US9915803B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.88
- half_field_deg: 38.87
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method
for manufacturing the optical system". It has 7 elements and one aspheric surface. The focal length
is 1 mm at f/2.88, with a half field of 38.87 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.87 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.2331 | 0.0654 | 1.53172 / 48.78 | element 1 |
| 2 | 0.6131 | 0.2945 | air |  |
| 3 | 0.6157 | 0.1371 | 1.795 / 45.31 | element 2 |
| 4 | 1.2285 | 0.1253 | air |  |
| 5 | infinity | 0.0709 | air | stop |
| 6 | 0.7852 | 0.1742 | 1.883 / 40.66 | element 3 |
| 7 | -1.1215 | 0.0327 | 1.75211 / 25.05 | element 4 |
| 8 | 3.6019 | 0.1308 | air |  |
| 9 | -0.5994 | 0.0381 | 1.69895 / 30.13 | element 5 |
| 10 | 0.7386 | 0.2002 | 1.79952 / 42.09 | element 6 |
| 11 | -1.0774 | 0.0109 | air |  |
| 12 | -1.7584 | 0.0817 | 1.7905 / 45.01 | element 7 |
| 13 | -1.486 | 0.6197 | air | asphere |
| 14 | infinity | 0.0997 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.0801 | air |  |
| 16 | infinity | 0.0381 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.0382 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 1.1761E+00 | 3.3115E+00 | 2.5924E-01 | -8.3866E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.209 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.87 deg | 0.79 | mm | 0.0158 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.0379019). The patent means something else, or the number was misread.
