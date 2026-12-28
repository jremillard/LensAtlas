# Camera lens, 7 elements, 14.45 mm, f/2.58

- lens: US8670194B2/embodiment-4
- source: US8670194B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.45
- f_number: 2.58
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Single focal length lens system,
interchangeable lens apparatus and camera system". It has 7 elements and 5 aspheric surfaces. The
focal length is 14.45 mm at f/2.58, with a half field of 37.3 degrees.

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
- Half field: 37.2974 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.9099 | 0.7 | 1.60602 / 57.4 | element 1, asphere |
| 2 | 8.2316 | 3.2432 | air | asphere |
| 3 | 12.6391 | 2.0108 | 1.8045 / 39.6 | element 2 |
| 4 | 112.869 | 2.0198 | air |  |
| 5 | infinity | 3.6808 | air | stop |
| 6 | infinity | 1.6984 | air |  |
| 7 | -5.7604 | 0.45 | 1.74077 / 27.8 | element 3 |
| 8 | -87.7837 | 0.01 | 1.56732 / 42.8 | element 4 |
| 9 | -87.7837 | 2.6512 | 1.8042 / 46.5 | element 5 |
| 10 | -8.1685 | 0.2 | air |  |
| 11 | 24.5054 | 4.4 | 1.60602 / 57.4 | element 6, asphere |
| 12 | -11.0642 | 1.8894 | air | asphere |
| 13 | -19.9882 | 0.7 | 1.684 / 31.3 | element 7, asphere |
| 14 | -105.1177 | 15.045313 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.85E-04 | 4.42E-06 | -5.27E-08 | 2.86E-10 |
| 2 | 0 | -2.87E-04 | -3.56E-07 | 6.41E-08 | -1.14E-09 |
| 11 | 0 | -6.37E-05 | 3.64E-07 | -2.81E-09 | 3.77E-11 |
| 12 | 0 | 1.47E-04 | 8.71E-07 | -1.25E-08 | 1.53E-10 |
| 13 | 2.83 | 5.75E-05 | 7.16E-07 | -7.82E-09 | 8.78E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.4499 | mm | 0.0578 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15.0452 | mm | 0.0602 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.2974 deg | 10 | mm | 0.2 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
