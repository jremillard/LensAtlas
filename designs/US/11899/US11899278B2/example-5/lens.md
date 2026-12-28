# Telephoto lens, 15 elements, 131.012 mm, f/1.85

- lens: US11899278B2/example-5
- source: US11899278B2
- example: Numerical Example 5, TABLE-US-00021 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 131.012
- f_number: 1.85
- half_field_deg: 9.38
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Sony Group Corporation from the patent "Imaging lens and imaging apparatus". It
has 15 elements and 2 aspheric surfaces. The focal length is 131.012 mm at f/1.85, with a half field
of 9.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.4087 | 9.0616 | 1.618 / 63.4 | element 1 |
| 2 | 378.6408 | 0.2 | air |  |
| 3 | 66.6896 | 11.8039 | 1.437 / 95.1 | element 2 |
| 4 | 150.1638 | 0.2 | air |  |
| 5 | 55.9219 | 16.8902 | 1.437 / 95.1 | element 3 |
| 6 | -13960 | 0.1 | air |  |
| 7 | 2000 | 2 | 1.85025 / 30.05 | element 4 |
| 8 | 62.1396 | 0.8594 | air |  |
| 9 | 63.5502 | 8.8238 | 1.59201 / 67.02 | element 5 |
| 10 | -2516.5692 | 2.7366 | air | asphere |
| 11 | 475.7445 | 4.0214 | 1.92286 / 20.88 | element 6 |
| 12 | -183.8657 | 2 | 1.58313 / 59.46 | element 7 |
| 13 | 40.9992 | 2.1728 | air |  |
| 14 | 59.0861 | 2 | 1.738 / 32.26 | element 8 |
| 15 | 40.5212 | 18.1957 | air |  |
| 16 | 253.3959 | 2.4104 | 2.001 / 29.13 | element 9 |
| 17 | 788.0514 | 2.1892 | air |  |
| 18 | infinity | 3 | air | stop |
| 19 | 97.7034 | 2.834 | 1.58313 / 59.46 | element 10, asphere |
| 20 | -576.18 | 16.4824 | air |  |
| 21 | 84.0852 | 3.2422 | 1.6134 / 44.27 | element 11 |
| 22 | -189.1276 | 2.6813 | air |  |
| 23 | -46.1804 | 2 | 1.48749 / 70.44 | element 12 |
| 24 | -55.8562 | 3 | air |  |
| 25 | -139.8697 | 3.7676 | 2.001 / 29.13 | element 13 |
| 26 | -38.5364 | 1 | 1.78472 / 25.72 | element 14 |
| 27 | -262.3875 | 2.5027 | air |  |
| 28 | -52.1488 | 2 | 1.95375 / 32.32 | element 15 |
| 29 | -346.3064 | 18.3247 | air |  |
| 30 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 31 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 1.355522E-06 | -6.081737E-10 | 5.026018E-13 | -2.645571E-16 |
| 19 | 0 | 2.72926E-06 | 5.037576E-10 | 1.695613E-12 | -1.855679E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 131.012 | mm | 0.524 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.38 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
