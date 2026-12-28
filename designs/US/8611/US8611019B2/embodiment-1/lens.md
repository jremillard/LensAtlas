# Zoom lens, 10 elements, 14.49 to 40.531 mm, f/3.64 to 5.82

- lens: US8611019B2/embodiment-1
- source: US8611019B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.531
- f_number: 3.64 to 5.82
- half_field_deg: 41.03 to 14.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 10 elements and 8 aspheric surfaces. The focal length is 14.49
to 40.531 mm at f/3.64 to 5.82, with a half field of 41.03 to 14.87 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 14.49 | 3.6407 | 41.0304 | 17.5761 | 1.758 | 5.6245 | 14.198856 |
| 2 | 24.2341 | 5.61663 | 24.5136 | 6.8883 | 6.2404 | 6.3287 | 14.198674 |
| 3 | 40.5306 | 5.82424 | 14.8734 | 0.6 | 13.2375 | 8.0476 | 14.197933 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.5281 | 0.65 | 1.91082 / 35.2 | element 1 |
| 2 | 8.5134 | 5.255 | air |  |
| 3 | -16.6949 | 0.4 | 1.5825 / 59.4 | element 2, asphere |
| 4 | -1000 | 0.2 | air | asphere |
| 5 | 33.9159 | 1.3211 | 1.94595 / 18 | element 3 |
| 6 | 229.2526 | d6 | air |  |
| 7 | 11.9533 | 2.2377 | 1.772 / 50 | element 4, asphere |
| 8 | -77.8899 | 1 | air | asphere |
| 9 | infinity | 2.1826 | air | stop |
| 10 | 76.8651 | 0.6462 | 1.8061 / 33.3 | element 5 |
| 11 | 7.0258 | 2.7887 | 1.497 / 81.6 | element 6 |
| 12 | -22.6265 | 1.2 | air |  |
| 13 | 38.5266 | 1.2072 | 1.53172 / 48.8 | element 7 |
| 14 | -136.8308 | d14 | air |  |
| 15 | -1379.0222 | 0.5 | 1.854 / 40.4 | element 8, asphere |
| 16 | 13.3566 | d16 | air | asphere |
| 17 | -35.5788 | 1.2015 | 1.54 / 56 | element 9, asphere |
| 18 | -32.0695 | 0.2255 | air | asphere |
| 19 | 27.456 | 2.8958 | 1.7495 / 35 | element 10 |
| 20 | -1000 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.14124E-04 | -2.17647E-06 | -2.07362E-07 | 8.70694E-09 | -1.38814E-10 | 7.81896E-13 |
| 4 | 0 | 3.22844E-05 | -1.06375E-06 | -2.91334E-07 | 1.19121E-08 | -1.95844E-10 | 1.18993E-12 |
| 7 | 0 | -5.57945E-05 | 2.02775E-06 | -9.66501E-08 | 1.33632E-09 | 0 | 0 |
| 8 | 0 | 4.81637E-05 | 1.45662E-06 | -8.44238E-08 | 1.27024E-09 | 0 | 0 |
| 15 | 0 | 1E-04 | -8.84471E-07 | -2.33778E-07 | 7.22972E-09 | 0 | 0 |
| 16 | 0 | 1.18694E-04 | 3.02878E-07 | -3.23719E-07 | 8.32838E-09 | 0 | 0 |
| 17 | 0 | 2.95647E-05 | 3.23076E-06 | -2.92716E-08 | 1.81954E-10 | -1.20803E-11 | 1.28027E-13 |
| 18 | 0 | -2.77783E-06 | 3.20395E-06 | -6.70201E-08 | 1.47522E-09 | -2.5523E-11 | 1.61216E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.49 | mm | 0.058 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.0304 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 24.2341 | mm | 0.0969 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 40.5306 | mm | 0.162 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
