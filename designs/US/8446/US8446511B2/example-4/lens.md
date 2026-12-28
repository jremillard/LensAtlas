# Zoom lens, 11 elements, 14.28 to 40.648 mm, f/3.62 to 5.76

- lens: US8446511B2/example-4
- source: US8446511B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.28 to 40.648
- f_number: 3.62 to 5.76
- half_field_deg: 40.65 to 14.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 11 elements and 5 aspheric surfaces. The focal length
is 14.28 to 40.648 mm at f/3.62 to 5.76, with a half field of 40.65 to 14.35 degrees. The table
gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d18 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.2799 | 3.6168 | 40.65 | 0.62682 | 26.61258 | 9.53901 | 1.87659 | 13.05636 |
| 2 | 24.23676 | 3.7115 | 23.3 | 12.15692 | 4.23361 | 15.13554 | 0.7892 | 20.08762 |
| 3 | 40.6478 | 5.7579 | 14.35 | 17.7709 | 3.5032 | 1.38514 | 1.96342 | 27.28711 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.9659 | 1.5 | 1.94595 / 17.98 | element 1 |
| 2 | 66.4601 | 4.5 | 1.6968 / 55.53 | element 2 |
| 3 | -428.6745 | d3 | air |  |
| 4 | -364.1506 | 1.2 | 1.7859 / 44.2 | element 3 |
| 5 | 14.9636 | 5.0888 | air |  |
| 6 | 78.2509 | 1.1 | 1.6935 / 53.2 | element 4, asphere |
| 7 | 25.3889 | 1.9268 | air |  |
| 8 | 24.5062 | 3.5 | 1.84666 / 23.78 | element 5 |
| 9 | 98.7596 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 19.8482 | 3.2676 | 1.497 / 81.54 | element 6, asphere |
| 12 | 259.8129 | 3.9935 | air |  |
| 13 | 18.9961 | 5.1811 | 1.76802 / 49.24 | element 7, asphere |
| 14 | -78.3736 | 0.4461 | air | asphere |
| 15 | 99.096 | 1.0701 | 1.92286 / 20.88 | element 8 |
| 16 | 16.4313 | 3.9836 | air |  |
| 17 | -1887.2477 | 2.2 | 1.71999 / 50.23 | element 9 |
| 18 | -29.1973 | d18 | air |  |
| 19 | 33.6509 | 1 | 1.7725 / 49.6 | element 10 |
| 20 | 13.4328 | 1 | 1.63296 / 24.01 | element 11 |
| 21 | 18.8235 | d21 | air | asphere |
| 22 | infinity | 4.2 | 1.51633 / 64.14 |  |
| 23 | infinity | 1.9417 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.2138E-05 | -2.0543E-08 | 4.2477E-10 | 0 |
| 11 | 0 | -5.6167E-06 | 2.7152E-07 | -6.8425E-09 | 4.1818E-11 |
| 13 | 0 | -9.4955E-09 | -1.9916E-07 | 5.9709E-09 | 0 |
| 14 | 0 | 7.6263E-05 | -4.0382E-07 | 9.1001E-09 | 0 |
| 21 | 0 | 1.5568E-06 | -2.3766E-08 | 4.9965E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.2799 | mm | 0.0571 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.65 deg, position 1 | 10.8 | mm | 0.216 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 24.23676 | mm | 0.0969 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 40.6478 | mm | 0.163 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
