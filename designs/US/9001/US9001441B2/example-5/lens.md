# Camera lens, 6 elements, 10.3 mm, f/2.92

- lens: US9001441B2/example-5
- source: US9001441B2
- example: Example 5, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.3
- f_number: 2.92
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped
therewith, and method for manufacturing imaging lens". It has 6 elements and 2 aspheric surfaces.
The focal length is 10.3 mm at f/2.92, with a half field of 39.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 367.5465 | 1 | 1.603 / 65.44 | element 1 |
| 2 | -368.4597 | 1.485 | air |  |
| 3 | 21.2966 | 1.1 | 1.58313 / 59.38 | element 2 |
| 4 | 4.4652 | 3.35 | air | asphere |
| 5 | 9.2118 | 3.5 | 1.7495 / 35.28 | element 3 |
| 6 | 129.9098 | 0.3 | air |  |
| 7 | infinity | 1.7 | air | stop |
| 8 | infinity | 1.6 | air |  |
| 9 | -10.787 | 1.1 | 1.8081 / 22.76 | 10 in the patent, element 4 |
| 10 | 46.2743 | 2.75 | 1.755 / 52.32 | 11 in the patent, element 5 |
| 11 | -11.6441 | 0.4 | air | 12 in the patent |
| 12 | 25.7948 | 2.95 | 1.59201 / 67.02 | 13 in the patent, element 6 |
| 13 | -13.3762 | 10.6489 | air | 14 in the patent, asphere |
| 14 | infinity | 0.5 | 1.51633 / 64.14 | 15 in the patent |
| 15 | infinity | 1.11 | air | 16 in the patent |
| 16 | infinity | 1.59 | 1.51633 / 64.14 | 17 in the patent |
| 17 | infinity | 0.3 | air | 18 in the patent |
| 18 | infinity | 0.7 | 1.51633 / 64.14 | 19 in the patent |
| 19 | infinity | 0.6663 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.6344 | 2.6809E-04 | 1.6171E-06 | 2.8446E-07 | 2.2563E-10 |
| 13 | -12.1665 | -3.9072E-04 | 1.3411E-05 | -2.246E-07 | 1.809E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.3 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface with power |  | 15.52 | mm | 0.0621 | printed | lens table of Example 5 in text.md |
| ih | image height of the chief ray, magnitude | 39.3 deg | 8.2 | mm | 0.164 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 7.96573). The
  patent means something else, or the number was misread.
- The space after surface 2, 14, 20 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
