# Zoom lens, 17 elements, 56.6 to 195 mm, f/4.5 to 6.45

- lens: US9664885B2/table-5
- source: US9664885B2
- example: TABLE-US-00005 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.6 to 195
- f_number: 4.5 to 6.45
- half_field_deg: 13.57 to 4.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including zoom lens". It has 17 elements and 2 aspheric surfaces. The focal length is 56.6 to 195 mm
at f/4.5 to 6.45, with a half field of 13.57 to 4.01 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d23 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 56.6 | 4.5 | 13.57 | 1.35 | 15.08 | 2 | 15 |
| 2 | 134.14 | 5.64 | 5.81 | 26.25 | 4.27 | 4.25 | 25.98 |
| 3 | 195 | 6.45 | 4.01 | 33.75 | 0.8 | 2.1 | 38.78 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.892 | 3 | 1.48749 / 70.2 | element 1 |
| 2 | 194.405 | 0.2 | air |  |
| 3 | 71.819 | 1.5 | 1.80610 / 40.9 | element 2 |
| 4 | 32.118 | 5.2 | 1.48749 / 70.2 | element 3 |
| 5 | -273.637 | d5 | air |  |
| 6 | -117.859 | 0.9 | 1.72000 / 50.2 | element 4 |
| 7 | 16.693 | 2.7 | 1.84666 / 23.9 | element 5 |
| 8 | 40.553 | 2.08 | air |  |
| 9 | -32.797 | 0.9 | 1.77250 / 49.6 | element 6 |
| 10 | 321.397 | d10 | air |  |
| 11 | 21.917 | 3.6 | 1.66672 / 48.3 | element 7 |
| 12 | -137.271 | 1.9 | air |  |
| 13 | 15.585 | 5 | 1.49700 / 81.5 | element 8 |
| 14 | -73.772 | 0.9 | 1.84666 / 23.9 | element 9 |
| 15 | 30.304 | 2.9 | air |  |
| 16 | infinity | 3.1 | air | stop |
| 17 | 89.177 | 2.2 | 1.58313 / 59.4 | element 10, asphere |
| 18 | 5000.000 | 3.5 | air | asphere |
| 19 | -77.256 | 1.5 | 1.80610 / 33.3 | element 11 |
| 20 | -18.820 | 0.6 | 1.69350 / 53.2 | element 12 |
| 21 | 24.634 | 3 | air |  |
| 22 | 17.658 | 2.8 | 1.48749 / 70.2 | element 13 |
| 23 | -34.750 | d23 | air |  |
| 24 | 289.119 | 0.6 | 1.69680 / 55.5 | element 14 |
| 25 | 11.213 | 2 | 1.54072 / 47.2 | element 15 |
| 26 | 29.096 | 12.89 | air |  |
| 27 | -28.990 | 3.3 | 1.76200 / 40.1 | element 16 |
| 28 | -13.622 | 1 | 1.51633 / 64.1 | element 17 |
| 29 | -63.329 | d29 | air |  |
| 30 | infinity | 1.5 | 1.54400 / 60.0 | prism, filter or cover glass |
| 31 | infinity | 1.73 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | 0 | -8.81267E-05 | 6.56231E-07 | 8.85959E-09 | -5.44212E-11 | -1.2851E-13 |
| 18 | 0 | 2.90566E-05 | 1.12847E-06 | 8.62328E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.6 | mm | 0.226 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.73 | mm | 0.0283 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.57 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 134.14 | mm | 0.537 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.73 | mm | 0.0671 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.81 deg, position 2 | 13.66 | mm | 0.295 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.73 | mm | 0.0975 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
