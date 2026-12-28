# Zoom lens, 9 elements, 5.12 to 34.13 mm, f/3.81 to 5.85

- lens: US8284497B2/example-1
- source: US8284497B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.12 to 34.13
- f_number: 3.81 to 5.85
- half_field_deg: 39.75 to 6.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
manufacturing zoom lens". It has 9 elements and 6 aspheric surfaces. The focal length is 5.12 to
34.13 mm at f/3.81 to 5.85, with a half field of 39.75 to 6.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 3.81 | 39.75 | 0.4963 | 10.6111 | 1.8929 | 3.4417 | 0.418308 |
| 2 | 13.22 | 5.36 | 17.35 | 6.6542 | 5.138 | 6.9171 | 3.8337 | 0.38265 |
| 3 | 34.13 | 5.85 | 6.95 | 14.5132 | 1.4175 | 8.8717 | 3.2657 | 0.396064 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.0505 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 13.9501 | 3.9 | 1.85135 / 40.1 | element 2 |
| 3 | 147.9135 | d3 | air | asphere |
| 4 | 40.3153 | 0.8 | 1.883 / 40.77 | element 3 |
| 5 | 5.741 | 2.4 | air |  |
| 6 | -700 | 0.7 | 1.85135 / 40.04 | element 4, asphere |
| 7 | 7.2742 | 0.55 | air | asphere |
| 8 | 8.7056 | 1.4 | 1.94595 / 17.98 | element 5 |
| 9 | 36.0222 | d9 | air |  |
| 10 | infinity | -0.25 | air | stop |
| 11 | 4.9392 | 2 | 1.49561 / 82.19 | element 6, asphere |
| 12 | -7.7613 | 0.45 | air | asphere |
| 13 | 5.6401 | 1.4 | 1.7725 / 49.61 | element 7 |
| 14 | -1991.1 | 0.45 | 1.90366 / 31.27 | element 8 |
| 15 | 3.2485 | 0.6 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 19.7012 | 2.5 | 1.53113 / 55.73 | element 9, asphere |
| 18 | -17.6818 | d18 | air |  |
| 19 | infinity | 0.21 | 1.5168 / 64.12 |  |
| 20 | infinity | 0.39 | air |  |
| 21 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.8357E-06 | -4.8326E-09 | 0 | 0 |
| 6 | 0 | -2.9073E-03 | 2.7758E-04 | -1.0875E-05 | 1.68E-07 |
| 7 | 0.3365 | -3.2517E-03 | 3.3121E-04 | -1.3966E-05 | 2.3361E-07 |
| 11 | 0.6252 | -2.533E-03 | -1.016E-04 | 0 | 0 |
| 12 | 2.8965 | 1.0779E-03 | 1.3097E-06 | 0 | 0 |
| 17 | 0 | 3.0469E-04 | 1.1162E-05 | -6.966E-07 | 1.7683E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.718 | mm | 0.0189 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.75 deg, position 1 | 4.05 | mm | 0.081 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 13.22 | mm | 0.0529 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.074 | mm | 0.0203 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 34.13 | mm | 0.137 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.519 | mm | 0.0181 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
