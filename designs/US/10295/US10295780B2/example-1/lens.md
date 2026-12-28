# Telephoto lens, 16 elements, 78.79 mm, f/2.88

- lens: US10295780B2/example-1
- source: US10295780B2
- example: Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 78.79
- f_number: 2.88
- half_field_deg: 10.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 16 elements and 2 aspheric surfaces. The focal length is 78.79 mm at f/2.88, with a half field
of 10.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.8423 | 5.44 | 1.72916 / 54.67 | element 1 |
| 2 | -119.8423 | 0.8 | air |  |
| 3 | 59.8966 | 5.67 | 1.497 / 81.54 | element 2 |
| 4 | -101.2948 | 0.71 | air |  |
| 5 | -67.2399 | 1.25 | 1.62588 / 35.7 | element 3 |
| 6 | 27.2189 | 0.8 | air |  |
| 7 | 25.2054 | 8.7 | 1.58313 / 59.46 | element 4, asphere |
| 8 | -75.345 | 2.34 | air | asphere |
| 9 | -115.0082 | 1 | 1.58913 / 61.13 | element 5 |
| 10 | 21.8873 | 3.2 | air |  |
| 11 | -168.1721 | 0.96 | 1.673 / 38.15 | element 6 |
| 12 | 22.32 | 3.54 | 2.00069 / 25.46 | element 7 |
| 13 | 95.1317 | 20.39 | air |  |
| 14 | infinity | 19.53 | air | stop |
| 15 | 75.2429 | 3.52 | 1.43875 / 94.66 | element 8 |
| 16 | -48.6919 | 0.1 | air |  |
| 17 | 51.9815 | 4.34 | 1.497 / 81.54 | element 9 |
| 18 | -33.69 | 1.1 | 1.84666 / 23.78 | element 10 |
| 19 | -60.0019 | 6.5 | air |  |
| 20 | -94.7357 | 2.57 | 2.00272 / 19.32 | element 11 |
| 21 | -33.867 | 0.91 | 1.697 / 48.52 | element 12 |
| 22 | 33.867 | 1.56 | air |  |
| 23 | 395.2263 | 0.9 | 1.53775 / 74.7 | element 13 |
| 24 | 31.3496 | 3.6 | air |  |
| 25 | 37.5229 | 3.41 | 1.95375 / 32.32 | element 14 |
| 26 | 709.7839 | 0.1 | air |  |
| 27 | 59.0208 | 4.9 | 1.5168 / 64.2 | element 15 |
| 28 | -43.109 | 1.07 | 1.95906 / 17.47 | element 16 |
| 29 | -528.8086 | 27.42 | air |  |
| 30 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 31 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | -3.4416765E-06 | -1.0271248E-08 | 7.8474028E-11 | -1.3012707E-12 | 5.9808897E-15 | 1.5649754E-17 | -3.3871063E-19 |
| 8 | 0 | -5.6320686E-07 | -7.1694496E-09 | 5.3448304E-11 | -8.255492E-13 | 2.069052E-15 | 8.6700401E-18 | -2.1215378E-20 |

| surface | A18 | A20 |
|---|---|---|
| 7 | 1.5229577E-21 | -2.5292727E-24 |
| 8 | -2.8133141E-22 | 7.4217077E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78.79 | mm | 0.315 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
