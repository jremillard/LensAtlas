# Camera lens, 21 elements, 81.6 mm, f/4.6

- lens: US8405915B2/example-3
- source: US8405915B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 81.6
- f_number: 4.6
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus and
zooming optical system manufacturing method". It has 21 elements and 2 aspheric surfaces. The focal
length is 81.6 mm at f/4.6, with a half field of 15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.6585 | 3.3 | 1.79952 / 42.2 | element 1 |
| 2 | 70.3321 | 11.5 | 1.49782 / 82.5 | element 2 |
| 3 | -857.8764 | 0.1 | air |  |
| 4 | 190.7087 | 3.3 | 1.49782 / 82.5 | element 3 |
| 5 | 476.9419 | 12.354 | air |  |
| 6 | 88.7228 | 3 | 1.84666 / 23.8 | element 4 |
| 7 | 62.1174 | 9.3 | 1.58913 / 61.2 | element 5 |
| 8 | 941.1159 | 2 | air |  |
| 9 | 812.8687 | 2 | 1.816 / 46.6 | element 6 |
| 10 | 54.5496 | 4.4 | air |  |
| 11 | -150.4014 | 2 | 1.755 / 52.3 | element 7 |
| 12 | 38.1674 | 6.8 | 1.8081 / 22.8 | element 8 |
| 13 | -214.5779 | 1.9 | air |  |
| 14 | -70.5145 | 2 | 1.816 / 46.6 | element 9 |
| 15 | 124.9509 | 52.6682 | air |  |
| 16 | 50.7734 | 5.2 | 1.72916 / 54.7 | element 10 |
| 17 | 564.7327 | 0.2 | air |  |
| 18 | 48.4637 | 7.8 | 1.603 / 65.4 | element 11 |
| 19 | 1669.2624 | 2 | 1.84666 / 23.8 | element 12 |
| 20 | 51.7876 | 0.4 | air |  |
| 21 | 55.164 | 5.4 | 1.59201 / 67 | element 13, asphere |
| 22 | -176.9769 | 6.877 | air |  |
| 23 | 59.9693 | 2 | 1.834 / 37.2 | element 14 |
| 24 | 34.0018 | 2.6 | air |  |
| 25 | -89.7301 | 1.8 | 1.7725 / 49.6 | element 15 |
| 26 | 43.2387 | 2.6 | 1.84666 / 23.8 | element 16 |
| 27 | 373.8436 | 3.3 | air |  |
| 28 | infinity | 19.8202 | air | stop |
| 29 | 22.1543 | 3.1 | 1.58913 / 61.2 | element 17 |
| 30 | 43.7426 | 4 | air |  |
| 31 | 34.8785 | 1.2 | 1.84666 / 23.8 | element 18 |
| 32 | 21.9591 | 0.9 | air |  |
| 33 | 27.2307 | 4.8 | 1.48749 / 70.5 | element 19, asphere |
| 34 | -64.5303 | 7.8087 | air |  |
| 35 | -31.6046 | 1.5 | 1.816 / 46.6 | element 20 |
| 36 | 32.9416 | 4.5 | 1.7552 / 27.5 | element 21 |
| 37 | -98.0294 | 54.938581 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | -0.8954 | -2.443E-06 | -1.3165E-09 | 1.4951E-12 | -2.4416E-15 |
| 33 | -1.3893 | 2.4812E-06 | -1.7862E-08 | 1.2944E-10 | -7.6888E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 81.6 | mm | 0.326 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 55 | mm | 0.22 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
