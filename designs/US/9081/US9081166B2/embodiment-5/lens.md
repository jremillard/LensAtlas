# Camera lens, 9 elements, 1 mm, f/1.45

- lens: US9081166B2/embodiment-5
- source: US9081166B2
- example: Embodiment 5, TABLE-US-00018 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.45
- half_field_deg: 14.39
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Inner focus
lens system, interchangeable lens apparatus and camera system". It has 9 elements and 4 aspheric
surfaces. The focal length is 1 mm at f/1.45, with a half field of 14.39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.3871 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5701 | 0.0929 | 1.7725 / 49.6 | element 1 |
| 2 | 1.1899 | 0.0819 | air |  |
| 3 | 0.532 | 0.0242 | 1.72825 / 28.3 | element 2 |
| 4 | 0.297 | 0.1492 | 1.55332 / 71.7 | element 3 |
| 5 | 0.9675 | 0.0606 | air | asphere |
| 6 | infinity | 0.0242 | air | stop |
| 7 | 1.454 | 0.0145 | 1.48749 / 70.4 | element 4 |
| 8 | 0.3517 | 0.1685 | air |  |
| 9 | 0.5641 | 0.0457 | 1.7725 / 49.5 | element 5, asphere |
| 10 | 42.1636 | 0.0303 | air | asphere |
| 11 | -1.722 | 0.0145 | 1.684 / 31.3 | element 6 |
| 12 | 0.5278 | 0.0531 | air | asphere |
| 13 | 0.4137 | 0.0848 | 1.48749 / 70.4 | element 7 |
| 14 | 0.6654 | 0.0369 | air |  |
| 15 | 0.8064 | 0.0581 | 2.001 / 29.1 | element 8 |
| 16 | -1.5372 | 0.1268 | air |  |
| 17 | -0.3589 | 0.0145 | 1.84666 / 23.8 | element 9 |
| 18 | -0.9305 | 0.171498 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.16534E+00 | 5.62977E-01 | 2.56569E+01 | 0 |
| 9 | 0 | 5.13449E-01 | 2.94646E+01 | -3.48257E+02 | 1.8606E+03 |
| 10 | 0 | 1.88801E+00 | 0 | 0 | 0 |
| 12 | 0 | -3.46522E+00 | 1.75023E+01 | -3.3094E+02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.1715 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
