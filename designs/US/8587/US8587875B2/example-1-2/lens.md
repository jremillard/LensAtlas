# Camera lens, 7 elements, 5.15 mm, f/2.7

- lens: US8587875B2/example-1-2
- source: US8587875B2
- example: Example 1-2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.15
- f_number: 2.7
- half_field_deg: 38.57
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 7 elements and 3 aspheric surfaces. The focal length is 5.15 mm at
f/2.7, with a half field of 38.57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.57 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.872 | 0.95 | 1.883 / 40.77 | element 1, asphere |
| 2 | 4.799 | 2.3 | air | asphere |
| 3 | 8.6689 | 1.5 | 2.0017 / 20.65 | element 2 |
| 4 | 14.5829 | 14.6119 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 6.1113 | 1.35 | 1.77377 / 47.18 | element 3, asphere |
| 7 | 45.9826 | 0.1 | air |  |
| 8 | 5.0297 | 1.7 | 1.71999 / 50.24 | element 4 |
| 9 | -60.1923 | 0.4 | 2.0033 / 28.27 | element 5 |
| 10 | 3.5398 | 0.57 | air |  |
| 11 | 17.9856 | 1.15 | 1.65844 / 50.88 | element 6 |
| 12 | -18.6844 | 4.804 | air |  |
| 13 | 19.3972 | 1.5 | 1.603 / 65.47 | element 7 |
| 14 | -40.7488 | 2.2919 | air |  |
| 15 | infinity | 0.21 | 1.5168 / 64.12 |  |
| 16 | infinity | 0.29 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 18 | infinity | 0.599802 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.0543 | -1.028E-05 | 2.6577E-07 | 0 | 0 |
| 2 | -0.8329 | 2.8789E-04 | 5.7992E-06 | -1.236E-07 | 2.9785E-09 |
| 6 | -0.8209 | 2.7698E-04 | 2.3058E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.15 | mm | 0.0206 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.6 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.57 deg | 3.9 | mm | 0.078 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
