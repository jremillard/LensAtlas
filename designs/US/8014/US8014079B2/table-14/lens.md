# Zoom lens, 9 elements, 4.658 to 34.899 mm, f/3.33 to 6.1

- lens: US8014079B2/table-14
- source: US8014079B2
- example: Table 14, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.658 to 34.899
- f_number: 3.33 to 6.1
- half_field_deg: 41.3 to 6.33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 9 elements and 6 aspheric surfaces. The focal length is 4.658 to 34.899 mm at f/3.33 to 6.1,
with a half field of 41.3 to 6.33 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6576 | 3.3326 | 41.3036 | 0.33 | 11.409 | 4.6839 | 3.9296 | 0.514296 |
| 2 | 12.7517 | 4.94447 | 16.7408 | 5.7469 | 4.9031 | 11.7645 | 3.6064 | 0.557613 |
| 3 | 34.8992 | 6.09992 | 6.3257 | 12.9724 | 0.89 | 16.7268 | 3.5415 | 0.600422 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.2856 | 0.65 | 1.84666 / 23.8 | element 1 |
| 2 | 12.3532 | 2.7951 | 1.68863 / 52.8 | element 2 |
| 3 | -346.3167 | d3 | air | asphere |
| 4 | infinity | 0.3 | 1.8047 / 41 | element 3 |
| 5 | 4.7106 | 2.681 | air | asphere |
| 6 | -14.5343 | 0.3 | 1.816 / 46.6 | element 4 |
| 7 | 40.3358 | 0.2655 | air |  |
| 8 | 13.6346 | 0.9625 | 1.94595 / 18 | element 5 |
| 9 | -567.2121 | d9 | air |  |
| 10 | infinity | 0.3 | air | stop |
| 11 | 4.4768 | 2.6631 | 1.51845 / 70 | element 6, asphere |
| 12 | -14.9696 | 0.1 | air | asphere |
| 13 | 5.1029 | 0.841 | 1.618 / 63.4 | element 7 |
| 14 | 8.0869 | 0.4 | 1.84666 / 23.8 | element 8 |
| 15 | 3.4793 | d15 | air |  |
| 16 | 24.4622 | 1.3422 | 1.58332 / 59.1 | element 9, asphere |
| 17 | -23.7328 | d17 | air | asphere |
| 18 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -8.3477E-07 | 1.13255E-06 | -5.18382E-08 | 1.27635E-09 | -1.64233E-11 | 8.67465E-14 |
| 5 | 0 | -3.64588E-04 | 4.20072E-07 | 1.56619E-06 | -4.30252E-07 | 3.19141E-08 | -9.4102E-10 |
| 11 | 0 | -6.77598E-04 | 1.00616E-04 | -2.5133E-05 | 4.59265E-06 | 2.30563E-07 | -8.03443E-08 |
| 12 | 0 | 1.60943E-03 | 2.6081E-04 | -8.00584E-05 | 1.92232E-05 | -1.16911E-06 | -4.40691E-08 |
| 16 | 0 | 1.71968E-04 | -2.4129E-05 | 2.29268E-06 | -5.46761E-08 | 0 | 0 |
| 17 | 0 | 3.13341E-04 | -4.75187E-05 | 3.2546E-06 | -7.11414E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6576 | mm | 0.0186 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.51439 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.3036 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 12.7517 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.55787 | mm | 0.00638 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 34.8992 | mm | 0.14 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.60099 | mm | 0.0174 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
