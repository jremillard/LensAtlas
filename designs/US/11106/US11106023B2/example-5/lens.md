# Zoom lens, 14 elements, 24.71 to 67.86 mm, f/4

- lens: US11106023B2/example-5
- source: US11106023B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.71 to 67.86
- f_number: 4
- half_field_deg: 43.3 to 16.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 14 elements and 4
aspheric surfaces. The focal length is 24.71 to 67.86 mm at f/4, with a half field of 43.3 to 16.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.71 | 4 | 43.3 | 2 | 24.595 | 4.555 | 6.007 | 18.04 |
| 2 | 46.3 | 4.16 | 23.8 | 16.993 | 8.932 | 7.16 | 3.402 | 31.781 |
| 3 | 67.86 | 4 | 16.5 | 31.289 | 3.628 | 9.062 | 1.5 | 39.888 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.28661 | 2.2 | 1.94595 / 18 | element 1 |
| 2 | 55.12139 | 7.465 | 1.83481 / 42.7 | element 2 |
| 3 | 416.58751 | d3 | air |  |
| 4 | 600 | 2 | 1.7433 / 49.3 | element 3, asphere |
| 5 | 14.79065 | 9.268 | air | asphere |
| 6 | -80 | 1.5 | 1.49782 / 82.6 | element 4 |
| 7 | 112.11004 | 0.15 | air |  |
| 8 | 35.97822 | 3.589 | 2.00069 / 25.5 | element 5 |
| 9 | 115.26124 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 22.34807 | 3.756 | 1.61881 / 63.9 | element 6, asphere |
| 12 | 215.30357 | 4.534 | air |  |
| 13 | 116.19602 | 4.736 | 1.618 / 63.3 | element 7 |
| 14 | -16.99559 | 1 | 1.61266 / 44.5 | element 8 |
| 15 | -42.70583 | 0.15 | air |  |
| 16 | -3080.1083 | 1 | 1.83481 / 42.7 | element 9 |
| 17 | 14.42589 | 4.664 | 1.49782 / 82.6 | element 10 |
| 18 | -73.51276 | d18 | air |  |
| 19 | -32.33307 | 1 | 1.801 / 34.9 | element 11 |
| 20 | -94.44385 | 0.415 | air |  |
| 21 | 34.51492 | 5.5 | 1.6935 / 53.2 | element 12 |
| 22 | -39.28206 | d22 | air | asphere |
| 23 | -146.73735 | 1.5 | 1.59319 / 67.9 | element 13 |
| 24 | 27.39699 | 2.426 | air |  |
| 25 | 58.23961 | 2.594 | 1.69895 / 30.1 | element 14 |
| 26 | 100 | d26 | air |  |
| 27 | infinity | 1.5 | 1.5168 / 64.1 |  |
| 28 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.94041E-06 | -1.27348E-08 | 2.13014E-11 | -1.37676E-14 |
| 5 | -1 | 2.59781E-05 | 6.01951E-08 | -1.23842E-10 | 2.09998E-13 |
| 11 | 0 | -1.43227E-05 | 1.69157E-08 | -3.97283E-10 | 1.27743E-12 |
| 22 | 0 | 1.66914E-05 | -1.21729E-08 | -1.24851E-12 | 9.57183E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.71 | mm | 0.0988 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 19.64 | mm | 0.0786 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.3 deg, position 1 | 21.7 | mm | 0.434 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 46.3 | mm | 0.185 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 33.38 | mm | 0.134 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 67.86 | mm | 0.271 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 41.487 | mm | 0.166 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
