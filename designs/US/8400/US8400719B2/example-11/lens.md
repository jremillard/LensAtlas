# Camera lens, 9 elements, 16.479 mm, f/1.43

- lens: US8400719B2/example-11
- source: US8400719B2
- example: Numerical Example 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.479
- f_number: 1.43
- half_field_deg: 33.97
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Lens system, interchangeable lens apparatus,
and camera system". It has 9 elements and 3 aspheric surfaces. The focal length is 16.479 mm at
f/1.43, with a half field of 33.97 degrees.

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
- Half field: 33.9723 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.3758 | 2.2037 | 1.883 / 40.8 | element 1 |
| 2 | 52.2556 | 0.2 | air |  |
| 3 | 36.8613 | 1 | 1.4971 / 81.6 | element 2 |
| 4 | 10.4848 | 9.0304 | air | asphere |
| 5 | infinity | 6.435 | air | stop |
| 6 | -11.3495 | 0.7 | 1.49461 / 28.1 | element 3 |
| 7 | 149.0943 | 0.01 | 1.56732 / 42.8 | element 4 |
| 8 | 149.0943 | 3.0202 | 1.93953 / 45.2 | element 5 |
| 9 | -20.9522 | 0.2 | air |  |
| 10 | 24.5332 | 4.9859 | 1.87406 / 46.8 | element 6 |
| 11 | -28.9302 | 0.01 | 1.56732 / 42.8 | element 7 |
| 12 | -28.9302 | 0.7 | 1.45242 / 27.2 | element 8 |
| 13 | 16.5643 | 2.3126 | air |  |
| 14 | 35.2817 | 2.692 | 1.58065 / 63 | element 9, asphere |
| 15 | -38.9579 | 16.497171 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | 2.71431E-05 | -5.5361E-07 | 2.21037E-08 | -2.31008E-10 | 0 | 1.78865E-14 |
| 14 | 0 | 1.34513E-05 | -1.45457E-07 | 1.79969E-09 | 2.18279E-11 | -4.62803E-13 | 0 |
| 15 | 13.2446 | 1.18483E-04 | -3.38852E-07 | 1.29101E-08 | -5.93769E-11 | -3.58767E-13 | 3.42944E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.4786 | mm | 0.0659 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.49734 | mm | 0.066 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.9723 deg | 10.1 | mm | 0.202 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
