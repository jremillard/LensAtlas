# Camera lens, 9 elements, 17 mm, f/1.75

- lens: US8400719B2/example-3
- source: US8400719B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17
- f_number: 1.75
- half_field_deg: 33.07
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Lens system, interchangeable lens apparatus,
and camera system". It has 9 elements and 3 aspheric surfaces. The focal length is 17 mm at f/1.75,
with a half field of 33.07 degrees.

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
- Half field: 33.0735 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.3395 | 1.6123 | 1.84666 / 23.8 | element 1 |
| 2 | 24.1201 | 0.2 | air | asphere |
| 3 | 12.5479 | 1 | 1.48749 / 70.4 | element 2 |
| 4 | 8.2559 | 5.3521 | air |  |
| 5 | infinity | 3.6896 | air | stop |
| 6 | -8.0655 | 0.7 | 1.73931 / 27.4 | element 3 |
| 7 | 61.9723 | 0.01 | 1.56732 / 42.8 | element 4 |
| 8 | 61.9723 | 2.6695 | 1.883 / 40.8 | element 5 |
| 9 | -13.0614 | 0.2 | air |  |
| 10 | 19.9669 | 4.4404 | 1.883 / 40.8 | element 6 |
| 11 | -14.4376 | 0.01 | 1.56732 / 42.8 | element 7 |
| 12 | -14.4376 | 0.7 | 1.66436 / 31.6 | element 8 |
| 13 | 14.7839 | 1.2362 | air |  |
| 14 | 26.4799 | 2.6807 | 1.81195 / 45.6 | element 9, asphere |
| 15 | -35.9083 | 16.499101 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -5.46482E-06 | -1.05369E-07 | 1.74342E-10 |
| 14 | 0 | 5.33899E-05 | 4.21138E-07 | 8.84863E-09 |
| 15 | -1.03675 | 1.18333E-04 | 2.68454E-07 | 1.96446E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17 | mm | 0.068 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.4991 | mm | 0.066 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.0735 deg | 10.2 | mm | 0.204 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
