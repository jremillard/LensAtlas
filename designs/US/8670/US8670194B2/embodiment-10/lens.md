# Camera lens, 8 elements, 14.49 mm, f/2.58

- lens: US8670194B2/embodiment-10
- source: US8670194B2
- example: Embodiment 10, TABLE-US-00028 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.49
- f_number: 2.58
- half_field_deg: 37.19
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Single focal length lens system,
interchangeable lens apparatus and camera system". It has 8 elements and 4 aspheric surfaces. The
focal length is 14.49 mm at f/2.58, with a half field of 37.19 degrees.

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
- Half field: 37.1889 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.0531 | 0.5 | 1.65308 / 58.3 | element 1 |
| 2 | 7.2806 | 2.18 | air |  |
| 3 | 55.6514 | 0.5 | 1.59789 / 61.6 | element 2 |
| 4 | 13.1823 | 0.2 | air |  |
| 5 | 8.7213 | 2.7556 | 1.80422 / 46.5 | element 3 |
| 6 | -95.3257 | 1.1055 | air |  |
| 7 | infinity | 4.7414 | air | stop |
| 8 | -5.2693 | 0.5 | 1.72218 / 28.1 | element 4 |
| 9 | -43.909 | 0.01 | 1.56732 / 42.8 | element 5 |
| 10 | -43.909 | 2.3931 | 1.772 / 50 | element 6 |
| 11 | -6.5063 | 2.034 | air | asphere |
| 12 | 30.561 | 3.6102 | 1.59 / 59 | element 7, asphere |
| 13 | -13.8265 | 1.2 | air | asphere |
| 14 | -29.799 | 0.7 | 1.689 / 31 | element 8, asphere |
| 15 | infinity | 14.469619 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 2.44E-04 | -9.62E-07 | 1.11E-07 | 3.72E-09 |
| 12 | 0 | 1.25E-04 | -6.25E-06 | 8.97E-08 | -4.04E-10 |
| 13 | 0 | 2.18E-04 | -7.76E-06 | 9.95E-08 | -3.61E-10 |
| 14 | 0 | 1.6E-04 | -6.6E-06 | 1.07E-07 | -6.59E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.4903 | mm | 0.058 | printed | TABLE-US-00028 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.4696 | mm | 0.0579 | printed | TABLE-US-00028 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.1889 deg | 10 | mm | 0.2 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
