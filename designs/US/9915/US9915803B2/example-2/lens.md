# Camera lens, 8 elements, 1 mm, f/2.88

- lens: US9915803B2/example-2
- source: US9915803B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 8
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
for manufacturing the optical system". It has 8 elements and one aspheric surface. The focal length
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
| 1 | 2.5432 | 0.0656 | 1.57957 / 53.74 | element 1 |
| 2 | 0.5326 | 0.4071 | air |  |
| 3 | 0.6168 | 0.142 | 1.7725 / 49.62 | element 2 |
| 4 | 1.1916 | 0.1256 | air |  |
| 5 | infinity | 0.0642 | air | stop |
| 6 | 0.8504 | 0.0328 | 1.7552 / 27.57 | element 3 |
| 7 | 0.5357 | 0.1398 | 1.83481 / 42.73 | element 4 |
| 8 | -3.2045 | 0.0164 | air |  |
| 9 | 4.7788 | 0.0328 | 1.69895 / 30.13 | element 5 |
| 10 | 1.2177 | 0.1093 | air |  |
| 11 | -0.6377 | 0.0382 | 1.74077 / 27.74 | element 6 |
| 12 | 1.3832 | 0.1011 | 1.883 / 40.66 | element 7 |
| 13 | -3.4888 | 0.0109 | air |  |
| 14 | -6.4196 | 0.0819 | 1.7905 / 45.01 | element 8 |
| 15 | -1.0007 | 0.729 | air | asphere |
| 16 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.0803 | air |  |
| 18 | infinity | 0.0382 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.0382 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | 1.2112E+00 | 4.137E+00 | 1.1038E+00 | -1.0369E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.21 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.87 deg | 0.79 | mm | 0.0158 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.0382611). The patent means something else, or the number was misread.
