# Zoom lens, 14 elements, 4.45 to 73.303 mm, f/3.44 to 6.16

- lens: US8542446B2/embodiment-3
- source: US8542446B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.45 to 73.303
- f_number: 3.44 to 6.16
- half_field_deg: 41.5 to 3.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 14 elements and 6 aspheric surfaces. The focal length is 4.45 to 73.303 mm at f/3.44 to 6.16,
with a half field of 41.5 to 3.03 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.4501 | 3.44164 | 41.5033 | 0.3 | 18.5099 | 3.619 | 2.1738 | 0.491317 |
| 2 | 18.0934 | 4.20219 | 11.9452 | 12.2557 | 5.2649 | 11.3314 | 2.0894 | 0.52222 |
| 3 | 73.3027 | 6.16157 | 3.033 | 24.486 | 0.3 | 12.4827 | 8.4551 | 0.458123 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.544 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 32.901 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 32.901 | 2.6109 | 1.497 / 81.6 | element 3 |
| 4 | -118.2034 | 0.15 | air |  |
| 5 | 24.2185 | 1.5259 | 1.72916 / 54.7 | element 4 |
| 6 | 50.9768 | d6 | air |  |
| 7 | 29.359 | 0.5 | 1.87702 / 37 | element 5, asphere |
| 8 | 5.2996 | 4.053 | air | asphere |
| 9 | -7.8908 | 0.3 | 1.72916 / 54.7 | element 6 |
| 10 | -60.1367 | 0.2368 | air |  |
| 11 | 41.5272 | 1.2755 | 1.94595 / 18 | element 7 |
| 12 | -26.558 | d12 | air |  |
| 13 | 6.0696 | 2.3711 | 1.58332 / 59.1 | element 8, asphere |
| 14 | -23.8815 | 0.3189 | air | asphere |
| 15 | 7.1432 | 1.3884 | 1.497 / 81.6 | element 9 |
| 16 | 109.6119 | 0.01 | 1.56732 / 42.8 | element 10 |
| 17 | 109.6119 | 0.3 | 1.90366 / 31.3 | element 11 |
| 18 | 4.9543 | 0.458 | air |  |
| 19 | 23.144 | 1.098 | 1.52996 / 55.8 | element 12 |
| 20 | -12.3013 | 0.4 | air |  |
| 21 | infinity | d21 | air | stop |
| 22 | 30.2047 | 0.5 | 1.883 / 40.8 | element 13 |
| 23 | 10.2695 | d23 | air |  |
| 24 | 10.6643 | 2.0427 | 1.52996 / 55.8 | element 14, asphere |
| 25 | -98.2282 | 2.8434 | air | asphere |
| 26 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -7.1579E-04 | 3.34579E-05 | -6.64896E-07 | 4.88846E-09 | 0 |
| 8 | 0 | -9.90606E-04 | -3.67284E-06 | 1.95498E-06 | -6.58573E-08 | 0 |
| 13 | 0 | -6.16082E-04 | -3.68104E-07 | -5.75983E-06 | 5.43157E-07 | -2.72234E-08 |
| 14 | 0 | 1.7834E-05 | -3.72044E-06 | -4.60879E-06 | 4.06332E-07 | -2.11784E-08 |
| 24 | 0 | -1.08567E-03 | 1.14745E-04 | -6.05001E-06 | 1.55891E-07 | -2.89195E-09 |
| 25 | 0 | -1.36541E-03 | 1.09701E-04 | -4.19438E-06 | 2.41875E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4501 | mm | 0.0178 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49135 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.5033 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 18.0934 | mm | 0.0724 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.52241 | mm | 0.00905 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.9452 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 73.3027 | mm | 0.293 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.45938 | mm | 0.0367 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.033 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
