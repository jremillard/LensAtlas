# Camera lens, 9 elements, 16.194 mm, f/1.7

- lens: US8400719B2/example-8
- source: US8400719B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.194
- f_number: 1.7
- half_field_deg: 34.32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Lens system, interchangeable lens apparatus,
and camera system". It has 9 elements and 2 aspheric surfaces. The focal length is 16.194 mm at
f/1.7, with a half field of 34.32 degrees.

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
- Half field: 34.3196 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.6284 | 3.8132 | 1.89196 / 36 | element 1 |
| 2 | -1570.5598 | 0.2938 | air |  |
| 3 | -349.3441 | 1 | 1.48749 / 70.4 | element 2 |
| 4 | 16.7996 | 12.6185 | air |  |
| 5 | infinity | 6.1546 | air | stop |
| 6 | -8.1986 | 0.7 | 1.76201 / 26.4 | element 3 |
| 7 | 52.3484 | 0.01 | 1.56732 / 42.8 | element 4 |
| 8 | 52.3484 | 3.9603 | 1.883 / 40.8 | element 5 |
| 9 | -12.5397 | 0.2 | air |  |
| 10 | 22.3968 | 5.6346 | 1.883 / 40.8 | element 6 |
| 11 | -25.7974 | 0.01 | 1.56732 / 42.8 | element 7 |
| 12 | -25.7974 | 0.7 | 1.65766 / 32.1 | element 8 |
| 13 | 23.3264 | 1.7209 | air |  |
| 14 | 32.6943 | 3.1842 | 1.72916 / 54.7 | element 9, asphere |
| 15 | -43.5549 | 16.509828 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | -2.09332E-05 | -2.18855E-07 | 9.61996E-10 |
| 15 | -1 | 4.01307E-05 | -2.61765E-07 | 2.2031E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.1935 | mm | 0.0648 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.50953 | mm | 0.066 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.3196 deg | 10 | mm | 0.2 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
