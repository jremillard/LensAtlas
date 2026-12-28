# Zoom lens, 12 elements, 14.4 to 43.416 mm, f/3.62 to 5.57

- lens: US8867145B2/embodiment-3
- source: US8867145B2
- example: Embodiment 3, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 43.416
- f_number: 3.62 to 5.57
- half_field_deg: 39.84 to 13.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus, and camera system". It has 12 elements and 3 aspheric surfaces. The focal length is 14.4
to 43.416 mm at f/3.62 to 5.57, with a half field of 39.84 to 13.74 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4002 | 3.62449 | 39.8403 | 0.4 | 3.4065 | 12.3305 | 23.484125 |
| 2 | 25.0041 | 4.8351 | 23.6095 | 7.3024 | 3.1847 | 5.6573 | 33.569305 |
| 3 | 43.4162 | 5.56588 | 13.7447 | 18.718 | 4.1065 | 1.6 | 44.184036 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.3226 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 26.9484 | 1.423 | air |  |
| 3 | 27.4133 | 5.3674 | 1.58913 / 61.3 | element 2 |
| 4 | -3741.8066 | d4 | air |  |
| 5 | 62.2682 | 0.7 | 1.7725 / 49.6 | element 3 |
| 6 | 9.1927 | 5.02 | air |  |
| 7 | -59.9366 | 0.7 | 1.7725 / 49.6 | element 4 |
| 8 | 18.7173 | 0.15 | air |  |
| 9 | 14.4193 | 3.7209 | 1.71736 / 29.5 | element 5 |
| 10 | -33.1666 | d10 | air |  |
| 11 | -17.1401 | 0.7 | 1.52996 / 55.8 | element 6, asphere |
| 12 | -244.9155 | d12 | air |  |
| 13 | 204.2579 | 1.5 | 1.713 / 53.9 | element 7 |
| 14 | -53.7327 | 1.5 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 15.7019 | 3.2368 | 1.62299 / 58.1 | element 8 |
| 17 | -14.7042 | 0.7 | 1.8061 / 33.3 | element 9 |
| 18 | 435.018 | 6.9035 | air |  |
| 19 | -236.8685 | 1.3475 | 1.52996 / 55.8 | element 10, asphere |
| 20 | -90.5584 | 1.6115 | air | asphere |
| 21 | 17.2604 | 3.6107 | 1.48749 / 70.4 | element 11 |
| 22 | -13.9354 | 0.6596 | air |  |
| 23 | -11.0142 | 0.8 | 1.7725 / 49.6 | element 12 |
| 24 | -51.0664 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 1.39196E-05 | -8.50233E-08 | -2.35288E-09 | 0 |
| 19 | 0 | 5.70926E-04 | -7.94359E-07 | 4.53692E-08 | -1.69327E-10 |
| 20 | 0 | 5.49448E-04 | 1.12374E-07 | 3.79362E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4002 | mm | 0.0576 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 23.48347 | mm | 0.0939 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.8403 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 25.0041 | mm | 0.1 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.56829 | mm | 0.134 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 43.4162 | mm | 0.174 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.18262 | mm | 0.177 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
