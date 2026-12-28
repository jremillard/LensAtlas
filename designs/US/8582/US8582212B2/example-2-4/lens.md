# Zoom lens, 8 elements, 14.28 to 41.16 mm, f/3.64 to 5.8

- lens: US8582212B2/example-2-4
- source: US8582212B2
- example: Example 2-4, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.28 to 41.16
- f_number: 3.64 to 5.8
- half_field_deg: 40.82 to 14.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens, and imaging apparatus incorporating
the same". It has 8 elements and 6 aspheric surfaces. The focal length is 14.28 to 41.16 mm at
f/3.64 to 5.8, with a half field of 40.82 to 14.77 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 14.28 | 3.64 | 40.82 | 26.874 | 1.7 | 8.587 |
| 2 | 24.241 | 4.5 | 24.62 | 12.04 | 4.817 | 16.249 |
| 3 | 41.16 | 5.8 | 14.765 | 3.1 | 9.576 | 28.185 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.978 | 1.8 | 1.788 / 47.37 | element 1 |
| 2 | 12.45 | 3.981 | air |  |
| 3 | 90 | 2 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 20.18 | 3.524 | air | asphere |
| 5 | 22.924 | 2.607 | 1.84666 / 23.78 | element 3 |
| 6 | 49.658 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 13.846 | 4.339 | 1.58313 / 59.46 | element 4, asphere |
| 9 | -30.911 | 3.937 | air | asphere |
| 10 | -49.029 | 1 | 1.8044 / 39.59 | element 5 |
| 11 | 9.821 | 4.813 | 1.497 / 81.54 | element 6 |
| 12 | -14.605 | d12 | air |  |
| 13 | 31.473 | 1.991 | 1.52542 / 55.78 | element 7, asphere |
| 14 | 14.165 | d14 | air | asphere |
| 15 | -74.64 | 2.8 | 1.801 / 34.97 | element 8 |
| 16 | -37.283 | 12.993 | air |  |
| 17 | infinity | 4 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 71.0698 | 2.8898E-06 | -2.8831E-07 | 3.5469E-09 | -2.3921E-11 |
| 4 | 1.868 | -4.2096E-05 | -5.0518E-07 | 2.7008E-09 | -2.7653E-11 |
| 8 | 0 | -3.241E-05 | 1.8766E-08 | 1.6634E-09 | -1.0526E-10 |
| 9 | 0 | 5.4652E-05 | 1.5262E-07 | -3.7265E-09 | -6.1662E-11 |
| 13 | -53.753 | 2.1154E-05 | -4.6684E-06 | 1.5965E-07 | -1.5934E-09 |
| 14 | -0.9154 | -1.8555E-04 | -2.237E-07 | 9.0088E-08 | -1.1775E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 16.431 | mm | 0.0657 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.82 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 24.241 | mm | 0.097 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 16.431 | mm | 0.0657 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 41.16 | mm | 0.165 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 16.428 | mm | 0.0657 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
