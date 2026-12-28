# Zoom lens, 6 elements, 4.747 to 16.532 mm, f/2.89 to 5.71

- lens: US7742235B2/example-1-6
- source: US7742235B2
- example: Numerical Example 1-6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.747 to 16.532
- f_number: 2.89 to 5.71
- half_field_deg: 38.19 to 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 5 aspheric surfaces. The focal length is 4.747 to 16.532 mm at f/2.89 to 5.71,
with a half field of 38.19 to 12.2 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.7475 | 2.8868 | 38.1898 | 14.5443 | 2.7844 | 4.3767 |
| 2 | 8.7879 | 3.81013 | 22.4175 | 5.789 | 7.9014 | 4.051 |
| 3 | 16.5318 | 5.71191 | 12.204 | 1.356 | 17.5048 | 2.4969 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.69591 | 1 | 1.9 / 34.5 | element 1 |
| 2 | 5.31144 | 1.6766 | air | asphere |
| 3 | 8.20655 | 1.6 | 2.14001 / 17 | element 2, asphere |
| 4 | 12.92607 | d4 | air |  |
| 5 | infinity | 0.35 | air | stop |
| 6 | 4.63241 | 2.5 | 1.80359 / 40.8 | element 3, asphere |
| 7 | -16.75005 | 0.4 | 1.80518 / 25.5 | element 4 |
| 8 | 4.08986 | 0.4769 | air |  |
| 9 | 16.2649 | 1.1441 | 1.7725 / 49.6 | element 5 |
| 10 | -16.2649 | d10 | air |  |
| 11 | 34.991 | 1.52 | 1.66547 / 55.2 | element 6, asphere |
| 12 | -19.75175 | d12 | air | asphere |
| 13 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.8874 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.52569 | 9.91831E-04 | -3.80305E-05 | 1.55672E-06 | -1.00099E-08 | -8.10532E-10 | 1.45996E-11 |
| 3 | 0 | 1.02754E-04 | -2.39064E-05 | 1.06717E-06 | -1.34725E-08 | -3.79007E-10 | 8.99162E-12 |
| 6 | -0.216738 | -3.6508E-04 | 3.15745E-05 | -9.36779E-06 | 1.02727E-06 | 0 | 0 |
| 11 | 0 | 8.92736E-05 | 1.25593E-05 | -5.70164E-07 | 0 | 0 | 0 |
| 12 | 0 | 4.23038E-04 | -3.06887E-05 | 4.747E-06 | -3.25614E-07 | 7.45183E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7475 | mm | 0.019 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.8874 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.1898 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 8.7879 | mm | 0.0352 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.86378 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.4175 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 16.5318 | mm | 0.0661 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.85479 | mm | 0.00827 | printed | TABLE-US-00016 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.204 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
