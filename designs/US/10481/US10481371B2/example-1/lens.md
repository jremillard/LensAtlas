# Wide-angle lens, 14 elements, 23.69 mm, f/4

- lens: US10481371B2/example-1
- source: US10481371B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.69
- f_number: 4
- half_field_deg: 50.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 14 elements and 4 aspheric surfaces. The focal length is 23.69 mm at f/4, with a half field of
50.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.647 | 1.74 | 1.6968 / 55.53 | element 1 |
| 2 | 18.8736 | 4.7514 | air |  |
| 3 | 29.0985 | 2.02 | 1.58313 / 59.38 | element 2, asphere |
| 4 | 14.3847 | 9.0566 | air | asphere |
| 5 | 332.1847 | 1.64 | 1.497 / 81.59 | element 3 |
| 6 | 20.9717 | 0.7957 | air |  |
| 7 | 25.2743 | 10.78 | 1.65412 / 39.73 | element 4 |
| 8 | -18.408 | 2.34 | 1.84666 / 23.78 | element 5 |
| 9 | -131.6846 | 6.348 | air |  |
| 10 | -112.5732 | 3.35 | 2.00069 / 25.43 | element 6 |
| 11 | -33.8019 | 8.5118 | air |  |
| 12 | infinity | 7.4861 | air | stop |
| 13 | 76.3971 | 2.25 | 1.54072 / 47.23 | element 7 |
| 14 | 31.4569 | 0.3603 | air |  |
| 15 | 29.9647 | 8.6 | 1.43875 / 94.66 | element 8 |
| 16 | -16.036 | 1.58 | 1.762 / 40.1 | element 9 |
| 17 | -22.0807 | 3.9687 | air |  |
| 18 | -120.8019 | 4.08 | 1.80625 / 40.91 | element 10, asphere |
| 19 | -40.3005 | 1.1655 | air | asphere |
| 20 | infinity | 1.8 | 1.72047 / 34.71 | element 11 |
| 21 | 22.732 | 6.11 | 1.497 / 81.59 | element 12 |
| 22 | 64.9909 | 2.518 | air |  |
| 23 | -173.3789 | 1.4 | 1.60342 / 38.03 | element 13 |
| 24 | 91.72 | 3.4827 | air |  |
| 25 | 77.795 | 7.51 | 1.53775 / 74.7 | element 14 |
| 26 | -77.795 | 20.2074 | air |  |
| 27 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 28 | infinity | 0.014411 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 3 | 1.3870981 | 1.3164601E-05 | 3.7489399E-05 | -9.0886271E-06 | 6.9230821E-07 | 1.2051507E-08 | -3.0922057E-09 | -1.8716276E-10 |
| 4 | -0.15178905 | 6.7671516E-05 | -8.6018398E-06 | 1.3169953E-05 | -5.4639754E-06 | 9.884111E-07 | -9.3642276E-08 | 5.358847E-09 |
| 18 | 2.1749483 | -2.0241709E-05 | 1.0107437E-05 | -6.5813373E-06 | 1.7046433E-06 | -2.1892518E-07 | 1.1207529E-08 | 4.5982414E-10 |
| 19 | -5.987165 | -1.6116072E-05 | -1.5085955E-06 | 2.0396242E-06 | -1.2725118E-06 | 3.5828518E-07 | -5.203591E-08 | 3.4286943E-09 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 3 | 3.2360551E-11 | -2.7750763E-13 | -1.0746371E-13 | 4.4146963E-15 | 1.3699526E-18 | -1.8537021E-18 |
| 4 | -3.7242141E-10 | 3.8140685E-11 | -2.1958768E-12 | 1.9430076E-14 | 2.9974805E-15 | -8.732049E-17 |
| 18 | -1.0981936E-10 | 1.1286182E-11 | -1.1325544E-12 | 8.407121E-14 | -3.3942895E-15 | 5.5092813E-17 |
| 19 | 4.475237E-11 | -2.3342677E-11 | 1.4508103E-12 | -2.4220469E-14 | -8.0819177E-16 | 2.7188905E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.69 | mm | 0.0948 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
