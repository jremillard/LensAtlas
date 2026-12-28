# Camera lens, 9 elements, 13.55 mm, f/2.58

- lens: US8670194B2/embodiment-8
- source: US8670194B2
- example: Embodiment 8, TABLE-US-00022 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.55
- f_number: 2.58
- half_field_deg: 39.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Single focal length lens system,
interchangeable lens apparatus and camera system". It has 9 elements and 2 aspheric surfaces. The
focal length is 13.55 mm at f/2.58, with a half field of 39.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.154 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25 | 0.7 | 1.58332 / 59.1 | element 1 |
| 2 | 6.811 | 3.7833 | air | asphere |
| 3 | 121.5537 | 0.45 | 1.56732 / 42.8 | element 2 |
| 4 | 10.3987 | 0.01 | 1.56732 / 42.8 | element 3 |
| 5 | 10.3987 | 1.8165 | 1.83481 / 42.7 | element 4 |
| 6 | -45.3778 | 0.1596 | air |  |
| 7 | infinity | 3.37 | air | stop |
| 8 | -21.9439 | 1.382 | 1.8042 / 46.5 | element 5 |
| 9 | -11.9289 | 2.5365 | air |  |
| 10 | infinity | 1.4596 | air |  |
| 11 | -9.3683 | 0.45 | 1.84666 / 23.8 | element 6 |
| 12 | 54.7443 | 0.01 | 1.56732 / 42.8 | element 7 |
| 13 | 54.7443 | 3.2928 | 1.8042 / 46.5 | element 8 |
| 14 | -9.9425 | 0.2 | air |  |
| 15 | 184.2954 | 1.5099 | 1.80359 / 40.8 | element 9 |
| 16 | -34.1785 | 16.568631 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 2.31E-05 | 5.94E-06 | -3.37E-07 | 8.57E-09 |
| 16 | 0 | 4.59E-05 | 8.54E-07 | -1.91E-08 | 1.88E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.5499 | mm | 0.0542 | printed | TABLE-US-00022 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.5688 | mm | 0.0663 | printed | TABLE-US-00022 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.154 deg | 10 | mm | 0.2 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
