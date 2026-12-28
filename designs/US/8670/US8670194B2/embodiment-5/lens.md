# Camera lens, 8 elements, 14 mm, f/2.58

- lens: US8670194B2/embodiment-5
- source: US8670194B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14
- f_number: 2.58
- half_field_deg: 38.28
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Single focal length lens system,
interchangeable lens apparatus and camera system". It has 8 elements and 5 aspheric surfaces. The
focal length is 14 mm at f/2.58, with a half field of 38.28 degrees.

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
- Half field: 38.2841 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40 | 0.7 | 1.60602 / 57.4 | element 1, asphere |
| 2 | 7.0453 | 2.5308 | air | asphere |
| 3 | 10.6092 | 1.6312 | 1.834 / 37.3 | element 2 |
| 4 | 23.1487 | 2.2104 | air |  |
| 5 | infinity | 2.1 | air | stop |
| 6 | infinity | 1.7567 | air |  |
| 7 | 11.2799 | 1.8165 | 1.834 / 37.3 | element 3 |
| 8 | 18.9238 | 2.5987 | air |  |
| 9 | -7.6599 | 0.45 | 1.80351 / 25 | element 4 |
| 10 | -307.3545 | 0.01 | 1.56732 / 42.8 | element 5 |
| 11 | -307.3545 | 2.9638 | 1.803 / 46.5 | element 6 |
| 12 | -9.0988 | 0.2 | air |  |
| 13 | 23.0003 | 2.928 | 1.60602 / 57.4 | element 7, asphere |
| 14 | -18.2631 | 1.6804 | air | asphere |
| 15 | -19.1459 | 0.7 | 1.684 / 31.3 | element 8, asphere |
| 16 | -47.6765 | 14.62268 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.18E-04 | 8.96E-06 | -1.17E-07 | 5.89E-10 |
| 2 | 0 | -3.26E-04 | -2.44E-06 | 3.94E-07 | -7.49E-09 |
| 13 | 0 | -5.12E-05 | -2.39E-06 | 2.19E-08 | -1.42E-10 |
| 14 | 0 | 1.34E-04 | -1.58E-06 | 2.67E-09 | 2.13E-10 |
| 15 | 3.54 | 1.09E-04 | 1E-07 | 1.06E-08 | 5.68E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.0001 | mm | 0.056 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.6225 | mm | 0.0585 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.2841 deg | 10 | mm | 0.2 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
