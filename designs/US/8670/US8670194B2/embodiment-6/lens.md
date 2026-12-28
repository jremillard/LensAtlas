# Camera lens, 8 elements, 13.669 mm, f/2.58

- lens: US8670194B2/embodiment-6
- source: US8670194B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.669
- f_number: 2.58
- half_field_deg: 38.88
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Single focal length lens system,
interchangeable lens apparatus and camera system". It has 8 elements and 3 aspheric surfaces. The
focal length is 13.669 mm at f/2.58, with a half field of 38.88 degrees.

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
- Half field: 38.8794 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.823 | 0.7 | 1.523 / 70.1 | element 1 |
| 2 | 7.9911 | 4.8229 | air | asphere |
| 3 | -8.9782 | 0.45 | 1.8061 / 33.3 | element 2 |
| 4 | -24.0973 | 0.2 | air |  |
| 5 | 19.0965 | 2.3401 | 1.8047 / 41 | element 3 |
| 6 | -11.7632 | -0.2 | air | asphere |
| 7 | infinity | 5.1963 | air | stop |
| 8 | infinity | 1.8598 | air |  |
| 9 | -5.9431 | 0.45 | 1.84666 / 23.8 | element 4 |
| 10 | -24.3314 | 0.01 | 1.56732 / 42.8 | element 5 |
| 11 | -24.3314 | 2.7698 | 1.7725 / 49.6 | element 6 |
| 12 | -7.431 | 0.2 | air |  |
| 13 | 119.2595 | 2.761 | 1.80359 / 40.8 | element 7 |
| 14 | -15.0188 | 1.6702 | air | asphere |
| 15 | -16.5468 | 0.5 | 1.84666 / 23.8 | element 8 |
| 16 | -26.1694 | 14.468855 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -5.7E-06 | -3.23E-06 | 1.68E-07 | -2.82E-09 |
| 6 | 0 | 1.44E-04 | 4.69E-06 | -3.93E-07 | 1.19E-08 |
| 14 | 0 | 7.94E-05 | 2.04E-07 | -2.42E-09 | 3.89E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.669 | mm | 0.0547 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.469 | mm | 0.0579 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.8794 deg | 10 | mm | 0.2 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
