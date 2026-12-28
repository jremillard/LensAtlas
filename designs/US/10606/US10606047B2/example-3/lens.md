# Zoom lens, 17 elements, 16.4 to 34 mm, f/2.83 to 2.87

- lens: US10606047B2/example-3
- source: US10606047B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 34
- f_number: 2.83 to 2.87
- half_field_deg: 53.8 to 30
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for manufacturing variable magnification optical system". It has 17 elements
and 5 aspheric surfaces. The focal length is 16.4 to 34 mm at f/2.83 to 2.87, with a half field of
53.8 to 30 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d15 | d23 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 2.83 | 53.8 | 29.641 | 3 | 12.88 | 24.417 |
| 2 | 23.95 | 2.81 | 39.6 | 12.756 | 11.881 | 6.82 | 31.945 |
| 3 | 34 | 2.87 | 30 | 2 | 16.064 | 1.2 | 45.425 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.30041 | 3 | 1.7669 / 46.9 | element 1, asphere |
| 2 | 16.7164 | 11.632 | air | asphere |
| 3 | -200 | 1.722 | 1.7669 / 46.9 | element 2, asphere |
| 4 | 119.78033 | 3.168 | air |  |
| 5 | -79.22706 | 1.7 | 1.497 / 81.7 | element 3 |
| 6 | 124.4392 | 1.2 | air |  |
| 7 | 62.3996 | 4.89 | 1.7552 / 27.6 | element 4 |
| 8 | -133.8642 | d8 | air |  |
| 9 | 48.51093 | 4.118 | 1.58313 / 59.4 | element 5 |
| 10 | -176.87394 | 0.1 | air |  |
| 11 | 49.08121 | 1.4 | 1.84666 / 23.8 | element 6 |
| 12 | 19.98762 | 4.835 | 1.60342 / 38 | element 7 |
| 13 | 63.37128 | 6.286 | air |  |
| 14 | 52.68721 | 4.196 | 1.497 / 81.7 | element 8 |
| 15 | -113.72899 | d15 | air |  |
| 16 | infinity | 3.263 | air | stop |
| 17 | -41.35615 | 1 | 1.90265 / 35.7 | element 9 |
| 18 | -2033.8438 | 0.1 | air |  |
| 19 | 95.41351 | 3.529 | 1.84666 / 23.8 | element 10 |
| 20 | -68.05697 | 2 | air |  |
| 21 | -115.66704 | 1 | 1.804 / 46.6 | element 11 |
| 22 | 41.08343 | 2.888 | 1.80518 / 25.4 | element 12 |
| 23 | 107.26614 | d23 | air | asphere |
| 24 | 33.80083 | 7.404 | 1.497 / 81.7 | element 13 |
| 25 | -44.75974 | 0.1 | air |  |
| 26 | 42.35968 | 8.006 | 1.56883 / 56 | element 14 |
| 27 | -28 | 1.5 | 1.90366 / 31.3 | element 15 |
| 28 | 37.91033 | 0.5 | air |  |
| 29 | 36.97974 | 8.146 | 1.7 / 48.1 | element 16 |
| 30 | -29.64467 | 2 | 1.80604 / 40.7 | element 17 |
| 31 | 60381.932 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.11419E-06 | 2.52394E-10 | -5.86932E-12 | 7.15071E-15 |
| 2 | -1 | 6.59539E-06 | -1.62162E-09 | 8.2864E-11 | -2.56086E-13 |
| 3 | 0 | -3.78859E-06 | -3.13736E-09 | 3.84551E-11 | -1.62364E-13 |
| 23 | 0 | -1.6807E-06 | -2.5218E-09 | 2.06388E-11 | -4.27009E-14 |
| 31 | 0 | 1.51955E-05 | 9.57967E-09 | -1.60225E-13 | -1.30459E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 24.417 | mm | 0.0977 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.8 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 23.95 | mm | 0.0958 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.945 | mm | 0.128 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.425 | mm | 0.182 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
