# Camera lens, 11 elements, 10.3 mm, f/3.64

- lens: US8934176B2/example-7
- source: US8934176B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.3
- f_number: 3.64
- half_field_deg: 39.39
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing optical system". It has 11 elements and 3 aspheric surfaces. The focal length is 10.3
mm at f/3.64, with a half field of 39.39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.39 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25 | 1.8 | 1.7433 / 49.32 | element 1 |
| 2 | 8.5722 | 5.23 | air | asphere |
| 3 | -31.9974 | 0.8 | 1.497 / 81.54 | element 2 |
| 4 | 25.7099 | 0.15 | air |  |
| 5 | 16.2678 | 2.16 | 1.84666 / 23.78 | element 3 |
| 6 | 33.0579 | 17.8651 | air |  |
| 7 | 27.356 | 0.8 | 1.79504 / 28.69 | element 4 |
| 8 | 12.7778 | 2.62 | 1.603 / 65.44 | element 5 |
| 9 | -27.784 | 2.3653 | air |  |
| 10 | infinity | 0.68 | air |  |
| 11 | 10.6214 | 2.34 | 1.603 / 65.44 | element 6 |
| 12 | 28.5797 | 1.86 | air |  |
| 13 | infinity | 1.1 | air | stop |
| 14 | -27.4165 | 1.37 | 1.82115 / 24.06 | element 7, asphere |
| 15 | -17.0648 | 0.8 | 1.755 / 52.32 | element 8 |
| 16 | 21.3149 | 0.55 | air |  |
| 17 | infinity | 3.2097 | air |  |
| 18 | 18.9858 | 2.05 | 1.6779 / 54.89 | element 9 |
| 19 | -30.446 | 0.15 | air | asphere |
| 20 | 155.5536 | 0.8 | 1.85026 / 32.35 | element 10 |
| 21 | 12.8042 | 2.38 | 1.603 / 65.44 | element 11 |
| 22 | -74.184 | 15.475644 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.1972 | -2.1183E-06 | -2.6605E-09 | 1.1966E-09 | -3.0855E-11 |
| 14 | -8.4148 | 2.7745E-05 | -2.0384E-06 | 2.7176E-07 | -9.6003E-09 |
| 19 | -0.7017 | 1.588E-04 | 1.8851E-06 | -5.0971E-08 | 8.8426E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15.4801 | mm | 0.0619 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.39 deg | 7.962 | mm | 0.159 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 14, A8. The table gives -2.7176E-07, and this file uses 2.7176E-07
  (another sign). Of all changes of one number it makes the picture sharpest: the blur on the axis
  is about 6 times smaller, and over the field about 7 times.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
