# Zoom lens, 17 elements, 24.8 to 67.9 mm, f/2.92

- lens: US11906716B2/example-1
- source: US11906716B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.8 to 67.9
- f_number: 2.92
- half_field_deg: 42.55 to 16.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 17 elements and 4 aspheric surfaces. The focal
length is 24.8 to 67.9 mm at f/2.92, with a half field of 42.55 to 16.92 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 | d25 | d27 | d33 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.8 | 2.92 | 42.55 | 1.78 | 19.285 | 9.167 | 5.179 | 2.679 | 6.128 | 11.929094 |
| 2 | 50 | 2.92 | 22.63 | 21.22 | 6.132 | 3.866 | 14.279 | 3.515 | 2.807 | 23.417196 |
| 3 | 67.9 | 2.92 | 16.92 | 30.246 | 2.013 | 1.493 | 19.018 | 2.616 | 1.953 | 28.610929 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 234.3873 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 109.518 | 5.2 | 1.755 / 52.34 | element 2 |
| 3 | 389.6852 | 0.2 | air |  |
| 4 | 59.0627 | 5.7 | 1.7725 / 49.62 | element 3 |
| 5 | 135.3649 | d5 | air |  |
| 6 | 218.442 | 2 | 1.74389 / 49.53 | element 4, asphere |
| 7 | 18.6957 | 9.658 | air |  |
| 8 | -59.6856 | 1.3 | 1.7725 / 49.62 | element 5 |
| 9 | 59.6856 | 0.442 | air |  |
| 10 | 39.2099 | 6.4 | 1.72825 / 28.38 | element 6 |
| 11 | -48.6731 | 1.933 | air |  |
| 12 | -26.4065 | 1.3 | 1.618 / 63.34 | element 7 |
| 13 | -71.7612 | d13 | air |  |
| 14 | infinity | 1.712 | air | stop |
| 15 | 71.8876 | 2.5 | 1.6937 / 53.32 | element 8, asphere |
| 16 | 127.6411 | 0.716 | air |  |
| 17 | 38.7492 | 5.9 | 1.59319 / 67.9 | element 9 |
| 18 | -105.4274 | d18 | air |  |
| 19 | 67.0276 | 1.3 | 1.738 / 32.33 | element 10 |
| 20 | 19.5126 | 9.7 | 1.49782 / 82.57 | element 11 |
| 21 | -50.5609 | d21 | air |  |
| 22 | -23.9237 | 1.2 | 1.72047 / 34.71 | element 12 |
| 23 | -56.2081 | 0.2 | air |  |
| 24 | 103.1749 | 5.9 | 1.59349 / 67 | element 13 |
| 25 | -33.0197 | d25 | air |  |
| 26 | -70.6288 | 3.5 | 1.79189 / 45.04 | element 14 |
| 27 | -38.2153 | d27 | air | asphere |
| 28 | -43.9824 | 3 | 1.94595 / 17.98 | element 15 |
| 29 | -32.4253 | 0.2 | air |  |
| 30 | -100.5837 | 1.5 | 1.85207 / 40.15 | element 16, asphere |
| 31 | 88.1634 | 7.847 | air |  |
| 32 | -25.2838 | 1.4 | 1.58913 / 61.22 | element 17 |
| 33 | -45.3661 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 5.27866E-06 | -5.41835E-09 | 1.33113E-11 | -2.04736E-14 | 2.0509E-17 |
| 15 | 0 | -4.55747E-06 | -1.40092E-10 | -8.81384E-13 | -8.42653E-15 | 0 |
| 27 | 0 | 1.09543E-05 | -2.36281E-08 | 1.42728E-10 | -5.02724E-13 | 7.518E-16 |
| 30 | 0 | -2.18913E-06 | -2.29301E-08 | 3.94582E-11 | -9.842E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.8 | mm | 0.0992 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.93 | mm | 0.0477 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.55 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.42 | mm | 0.0937 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 28.62 | mm | 0.114 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
