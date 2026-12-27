# Camera lens, 5 elements, 36.05 mm, f/2.91

- lens: US8867146B2/example-4
- source: US8867146B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.05
- f_number: 2.91
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped
therewith, and method for manufacturing imaging lens". It has 5 elements and 2 aspheric surfaces.
The focal length is 36.05 mm at f/2.91, with a half field of 31.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.495 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.7806 | 1.8 | 1.6935 / 53.18 | element 1 |
| 2 | 14.0003 | 2 | air | asphere |
| 3 | 19.5039 | 2.25 | 1.883 / 40.76 | element 2 |
| 4 | 69.7968 | 0.68 | air |  |
| 5 | infinity | 4.71 | air |  |
| 6 | infinity | 4.0386 | air | stop |
| 7 | infinity | 3.27 | air |  |
| 8 | -11.5058 | 1.95 | 1.8081 / 22.76 | element 3 |
| 9 | -25.1369 | 5.3 | 1.755 / 52.32 | element 4 |
| 10 | -14.6493 | 0.2 | air |  |
| 11 | 124.7523 | 4.51 | 1.59319 / 67.87 | element 5 |
| 12 | -35.9919 | 37.6981 | air | asphere |
| 13 | infinity | 2.1 | 1.5168 / 64.11 |  |
| 14 | infinity | 1 | 2 / 14.0003 | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.055 | -5.5801E-05 | -9.334E-07 | 9.287E-09 | -1.5473E-10 |
| 12 | -5.187 | -4.0077E-06 | 1.9288E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.05 | mm | 0.144 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 40.8 | mm | 0.163 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.495 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 41.0813). The
  patent means something else, or the number was misread.
