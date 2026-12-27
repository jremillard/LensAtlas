# Camera lens, 5 elements, 14.26 mm, f/2.92

- lens: US7940478B2/example-1-8
- source: US7940478B2
- example: Example 1-8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.26
- f_number: 2.92
- half_field_deg: 31.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus and method for
forming image using this imaging lens". It has 5 elements and 2 aspheric surfaces. The focal length
is 14.26 mm at f/2.92, with a half field of 31.25 degrees.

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
- Half field: 31.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.0077 | 1.3 | 1.6779 / 54.89 | element 1 |
| 2 | 5.3933 | 0.6 | air | asphere |
| 3 | 7.5715 | 1.95 | 1.883 / 40.76 | element 2 |
| 4 | 28.3663 | 0.25 | air |  |
| 5 | infinity | 1.75 | air |  |
| 6 | infinity | 2.0376 | air | stop |
| 7 | infinity | 1.25 | air |  |
| 8 | -5.2273 | 0.98 | 1.8081 / 22.76 | element 3 |
| 9 | -15.1471 | 2.88 | 1.755 / 52.32 | element 4 |
| 10 | -6.7013 | 0.2 | air |  |
| 11 | 23.0044 | 2.94 | 1.59201 / 67.02 | element 5 |
| 12 | -20.7345 | 8.96 | air | asphere |
| 13 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 14 | infinity | 4.6 | air |  |
| 15 | infinity | 1.87 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 18 | infinity | -0.709556 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.7327 | -9.1467E-04 | -4.4123E-05 | 8.7126E-07 | -2.7436E-07 |
| 12 | -20 | -1.4487E-04 | 4.4684E-06 | -5.575E-08 | 3.1253E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.26 | mm | 0.057 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5348 | mm | 0.00713 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.25 deg | 8.5 | mm | 0.17 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated -0.709556). The
  patent means something else, or the number was misread.
