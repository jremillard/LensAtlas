# Camera lens, 9 elements, 16.987 mm, f/1.77

- lens: US8400719B2/example-2
- source: US8400719B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.987
- f_number: 1.77
- half_field_deg: 32.99
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Lens system, interchangeable lens apparatus,
and camera system". It has 9 elements and 2 aspheric surfaces. The focal length is 16.987 mm at
f/1.77, with a half field of 32.99 degrees.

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
- Half field: 32.9941 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.4087 | 2.9845 | 1.894 / 35.1 | element 1, asphere |
| 2 | 68.8463 | 0.2 | air |  |
| 3 | 39.2891 | 1 | 1.51788 / 70.1 | element 2 |
| 4 | 11.6521 | 11.182 | air |  |
| 5 | infinity | 4.07 | air | stop |
| 6 | -9.3839 | 0.7 | 1.75018 / 26.9 | element 3 |
| 7 | 27.947 | 0.01 | 1.56732 / 42.8 | element 4 |
| 8 | 27.947 | 3.5055 | 1.883 / 40.8 | element 5 |
| 9 | -14.1399 | 0.2 | air |  |
| 10 | 18.8335 | 5.4962 | 1.883 / 40.8 | element 6 |
| 11 | -22.7906 | 0.01 | 1.56732 / 42.8 | element 7 |
| 12 | -22.7906 | 0.7 | 1.63911 / 33.6 | element 8 |
| 13 | 15.9169 | 1.1303 | air |  |
| 14 | 24.7666 | 2.586 | 1.68863 / 52.9 | element 9 |
| 15 | -56.9936 | 16.221325 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -4.57047E-06 | 1.32032E-09 | 0 |
| 15 | -1 | 9.04831E-05 | 3.96224E-08 | 4.6774E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.9873 | mm | 0.0679 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.221 | mm | 0.0649 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.9941 deg | 10.2 | mm | 0.204 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
