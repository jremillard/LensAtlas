# Zoom lens, 11 elements, 10.3 to 29.1 mm, f/3.64 to 5.86

- lens: US8934176B2/example-14
- source: US8934176B2
- example: Example 14, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 29.1
- f_number: 3.64 to 5.86
- half_field_deg: 39.39 to 15.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing optical system". It has 11 elements and 3 aspheric surfaces. The focal length is 10.3
to 29.1 mm at f/3.64 to 5.86, with a half field of 39.39 to 15.34 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d20 |
|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.64 | 39.39 | 17.8651 | 3.7597 | 15.476009 |
| 2 | 18.75 | 4.23 | 23.28 | 5.8489 | 2.164 | 25.276313 |
| 3 | 29.1 | 5.86 | 15.335 | 1 | 1.55 | 36.779204 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25 | 1.8 | 1.7433 / 49.32 | element 1 |
| 2 | 8.5722 | 5.23 | air | asphere |
| 3 | -31.9974 | 0.8 | 1.497 / 81.54 | element 2 |
| 4 | 25.7099 | 0.15 | air |  |
| 5 | 16.2678 | 2.16 | 1.84666 / 23.78 | element 3 |
| 6 | 33.0579 | d6 | air |  |
| 7 | 27.356 | 0.8 | 1.79504 / 28.69 | element 4 |
| 8 | 12.7778 | 2.62 | 1.603 / 65.44 | element 5 |
| 9 | -27.784 | 3.04 | air |  |
| 10 | 10.6214 | 2.34 | 1.603 / 65.44 | element 6 |
| 11 | 28.5797 | 1.86 | air |  |
| 12 | infinity | 1.1 | air | stop |
| 13 | -27.4165 | 1.37 | 1.82115 / 24.06 | element 7, asphere |
| 14 | -17.0648 | 0.8 | 1.755 / 52.32 | element 8 |
| 15 | 21.3149 | d15 | air |  |
| 16 | 18.9858 | 2.05 | 1.6779 / 54.89 | element 9 |
| 17 | -30.446 | 0.15 | air | asphere |
| 18 | 155.5536 | 0.8 | 1.85026 / 32.35 | element 10 |
| 19 | 12.8042 | 2.38 | 1.603 / 65.44 | element 11 |
| 20 | -74.184 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.1972 | -2.1183E-06 | -2.6605E-09 | 1.1966E-09 | -3.0855E-11 |
| 13 | -8.4148 | 2.7745E-05 | -2.0384E-06 | 2.7176E-07 | -9.6003E-09 |
| 17 | -0.7017 | 1.588E-04 | 1.8851E-06 | -5.0971E-08 | 8.8426E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.4801 | mm | 0.0619 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.39 deg, position 1 | 7.96 | mm | 0.159 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 18.75 | mm | 0.075 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.2812 | mm | 0.101 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 36.7848 | mm | 0.147 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 13, A8. The table gives -2.7176E-07, and this file uses 2.7176E-07
  (another sign). Of all changes of one number it makes the picture sharpest: the blur on the axis
  is about 60 times smaller, and over the field about 34 times.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- The focus on the axis is not sharp at position 2 with the printed numbers and F-number. It gets
  sharp with A8 of surface 13 with the opposite sign, so that term may be misprinted. The table has
  it as printed.
