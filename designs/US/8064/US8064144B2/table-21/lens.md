# Zoom lens, 12 elements, 4.753 to 83.98 mm, f/2.92 to 5.08

- lens: US8064144B2/table-21
- source: US8064144B2
- example: Table 21, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.753 to 83.98
- f_number: 2.92 to 5.08
- half_field_deg: 38.6 to 2.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 4 aspheric surfaces. The focal length is 4.753 to 83.98 mm at f/2.92 to 5.08,
with a half field of 38.6 to 2.43 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7532 | 2.92135 | 38.6042 | 0.6 | 26.7016 | 6.5447 | 6.0094 | 1.177248 |
| 2 | 32.997 | 3.38151 | 6.2756 | 21.7525 | 3.2299 | 4.4121 | 12.8395 | 0.873767 |
| 3 | 83.9796 | 5.08174 | 2.4298 | 26.3849 | 2.1 | 25.5257 | 3.4581 | 0.896577 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.58027 | 0.2988 | 1.84666 / 23.8 | element 1 |
| 2 | 29.13959 | 4.6403 | 1.497 / 81.6 | element 2 |
| 3 | 3144.16519 | 0.15 | air |  |
| 4 | 26.07049 | 3.1547 | 1.725 / 54 | element 3 |
| 5 | 64.13617 | d5 | air |  |
| 6 | 113.44694 | 1.4 | 1.8047 / 41 | element 4, asphere |
| 7 | 6.91788 | 5.0143 | air | asphere |
| 8 | -14.58562 | 0.3 | 1.71891 / 54.3 | element 5 |
| 9 | 50.43219 | 0.3064 | air |  |
| 10 | 20.56042 | 1.7788 | 1.847 / 23.8 | element 6 |
| 11 | -25.90405 | 0.55 | 1.725 / 54 | element 7 |
| 12 | -284.10307 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 10.21465 | 2.8765 | 1.5905 / 61.9 | element 8, asphere |
| 15 | -29.79241 | 2.196 | air |  |
| 16 | 10.32052 | 1.1195 | 1.66979 / 56.9 | element 9 |
| 17 | -41.9403 | 0.4492 | 1.71166 / 31.8 | element 10 |
| 18 | 6.68552 | d18 | air |  |
| 19 | 14.65464 | 2.8874 | 1.60602 / 57.4 | element 11, asphere |
| 20 | -16.44133 | 0.5498 | 1.84704 / 23.8 | element 12 |
| 21 | -37.86003 | d21 | air |  |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.01937E-04 | -2.56319E-06 | 1.52224E-08 | -3.89292E-11 |
| 7 | 0 | 2.05664E-04 | 2.06908E-06 | 4.49468E-08 | -1.25683E-09 |
| 14 | 0 | -1.72554E-04 | 1.33674E-06 | -2.02892E-07 | 7.52576E-09 |
| 19 | 0 | -1.62255E-05 | 6.87596E-07 | -4.80109E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7532 | mm | 0.019 | printed | TABLE-US-00021 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.1773 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.6042 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 32.997 | mm | 0.132 | printed | TABLE-US-00021 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87395 | mm | 0.0165 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 83.9796 | mm | 0.336 | printed | TABLE-US-00021 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.89751 | mm | 0.042 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
