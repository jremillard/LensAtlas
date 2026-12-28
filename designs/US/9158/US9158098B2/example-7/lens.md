# Zoom lens, 13 elements, 4.55 to 174.87 mm, f/3.88 to 6.83

- lens: US9158098B2/example-7
- source: US9158098B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 174.87
- f_number: 3.88 to 6.83
- half_field_deg: 42.7 to 1.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and zoom lens used in
image pickup apparatus". It has 13 elements and 8 aspheric surfaces. The focal length is 4.55 to
174.87 mm at f/3.88 to 6.83, with a half field of 42.7 to 1.35 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 3.88 | 42.7 | 0.46 | 17.18 | 1.83 | 3.22 | 7.56 |
| 2 | 28.21 | 5 | 8.05 | 20.16 | 6.25 | 15.23 | 3.64 | 3.75 |
| 3 | 174.87 | 6.83 | 1.35 | 29.59 | 0.5 | 10.36 | 26.19 | 1.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.37 | 1 | 1.91082 / 35.25 | element 1 |
| 2 | 37.006 | 0.13 | air |  |
| 3 | 38.955 | 3 | 1.497 / 81.54 | element 2 |
| 4 | -2000 | 0.1 | air |  |
| 5 | 34.434 | 3.03 | 1.43875 / 94.93 | element 3 |
| 6 | 343.788 | 0.1 | air |  |
| 7 | 28.937 | 2.97 | 1.43875 / 94.93 | element 4 |
| 8 | 125.948 | d8 | air |  |
| 9 | -29.34 | 0.4 | 1.864 / 40.58 | element 5, asphere |
| 10 | 7.822 | 2.1 | air | asphere |
| 11 | -9.841 | 0.45 | 1.72916 / 54.68 | element 6 |
| 12 | 18.193 | 0.54 | air |  |
| 13 | 20.934 | 1.45 | 1.94595 / 17.98 | element 7 |
| 14 | -38.153 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 6.678 | 2.62 | 1.58313 / 59.46 | element 8, asphere |
| 17 | -28.041 | 0.79 | air | asphere |
| 18 | 28.952 | 0.8 | 1.91082 / 35.25 | element 9 |
| 19 | 4.989 | 2.86 | 1.48749 / 70.23 | element 10 |
| 20 | -14.515 | d20 | air | asphere |
| 21 | 486.61 | 0.58 | 1.497 / 81.54 | element 11 |
| 22 | 12.431 | d22 | air | asphere |
| 23 | 20.359 | 1.71 | 1.4971 / 81.56 | element 12, asphere |
| 24 | -13.318 | 0.12 | air | asphere |
| 25 | -21.3 | 0.36 | 1.8044 / 39.59 | element 13 |
| 26 | -27.293 | d26 | air |  |
| 27 | infinity | 1 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 4.75888E-04 | -4.84163E-06 | -4.61247E-08 | 1.91567E-09 |
| 10 | 0 | 3.05511E-04 | 7.96439E-06 | -4.67707E-07 | 3.18936E-08 |
| 16 | 0 | -3.40099E-04 | -1.19695E-06 | -1.11057E-07 | 1.97228E-09 |
| 17 | 0 | 2.42137E-04 | -1.18219E-06 | 4.72774E-08 | 1.98463E-09 |
| 20 | 0 | -1.02403E-04 | -3.30056E-06 | -2.57322E-08 | -1.85061E-08 |
| 22 | 0 | -2.29882E-05 | 3.20844E-06 | -2.47246E-08 | 1.22198E-08 |
| 23 | 0 | 1.43207E-04 | -1.90161E-05 | 1.31754E-06 | -2.63736E-08 |
| 24 | 0 | 3.75312E-04 | -3.36777E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.7 deg, position 1 | 3.53 | mm | 0.0706 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 28.21 | mm | 0.113 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 174.87 | mm | 0.699 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
