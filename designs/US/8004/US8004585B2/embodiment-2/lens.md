# Zoom lens, 14 elements, 14.4 to 43.971 mm, f/3.61 to 5.49

- lens: US8004585B2/embodiment-2
- source: US8004585B2
- example: Embodiment 2, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 43.971
- f_number: 3.61 to 5.49
- half_field_deg: 40.54 to 14.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 14 elements and one aspheric surface. The focal length is 14.4
to 43.971 mm at f/3.61 to 5.49, with a half field of 40.54 to 14.16 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4 | 3.60956 | 40.5373 | 0.5 | 2.5839 | 10.3985 | 15.173322 |
| 2 | 25.1643 | 4.87199 | 24.6639 | 2.8614 | 2.3994 | 4.2145 | 27.318375 |
| 3 | 43.9713 | 5.49083 | 14.1615 | 15.6225 | 3.1538 | 1.6 | 33.304202 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.8333 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 20.7706 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 20.7706 | 6.2859 | 1.8042 / 46.5 | element 3 |
| 4 | 116.3928 | d4 | air |  |
| 5 | 38.7166 | 0.7 | 1.883 / 40.8 | element 4 |
| 6 | 8.8074 | 4.8072 | air |  |
| 7 | -44.403 | 0.7 | 1.8042 / 46.5 | element 5 |
| 8 | 23.1154 | 0.15 | air |  |
| 9 | 15.4044 | 3.1537 | 1.84666 / 23.8 | element 6 |
| 10 | -49.2105 | d10 | air |  |
| 11 | -18.0148 | 0.8 | 1.8042 / 46.5 | element 7 |
| 12 | -132.8538 | d12 | air |  |
| 13 | 48.6062 | 2.0321 | 1.51443 / 63.3 | element 8 |
| 14 | -18.578 | 3 | air | asphere |
| 15 | infinity | 0.8 | air | stop |
| 16 | 9.8131 | 2.84 | 1.49475 / 69.6 | element 9 |
| 17 | -36.8006 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | -36.8006 | 0.9693 | 1.76995 / 27.6 | element 11 |
| 19 | 29.1622 | 9.4676 | air |  |
| 20 | 84.0733 | 2.0838 | 1.48749 / 70.4 | element 12 |
| 21 | -20.12 | 1.6846 | air |  |
| 22 | -8.4202 | 0.8 | 1.75221 / 51.7 | element 13 |
| 23 | -15.6855 | 0.15 | air |  |
| 24 | 26.624 | 2.3961 | 1.54929 / 46.8 | element 14 |
| 25 | 6476.6787 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.0662676 | 2.73404E-05 | 2.59552E-08 | 6.74138E-10 | -1.11287E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.17359 | mm | 0.0607 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.5373 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 25.1643 | mm | 0.101 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.31874 | mm | 0.109 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 43.9713 | mm | 0.176 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 33.30463 | mm | 0.133 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
