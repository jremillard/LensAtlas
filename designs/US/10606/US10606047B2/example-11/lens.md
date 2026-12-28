# Zoom lens, 18 elements, 16.4 to 34 mm, f/2.87 to 2.89

- lens: US10606047B2/example-11
- source: US10606047B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 34
- f_number: 2.87 to 2.89
- half_field_deg: 53.9 to 30.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for manufacturing variable magnification optical system". It has 18 elements
and 5 aspheric surfaces. The focal length is 16.4 to 34 mm at f/2.87 to 2.89, with a half field of
53.9 to 30.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d24 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 2.87 | 53.9 | 25.6 | 3 | 12 | 27.863 |
| 2 | 23.5 | 2.87 | 41 | 11.386 | 8.552 | 6.202 | 36.595 |
| 3 | 34 | 2.89 | 30.4 | 2 | 11.709 | 1.2 | 51.713 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.25229 | 3 | 1.7669 / 46.9 | element 1, asphere |
| 2 | 16.79439 | 13.642 | air | asphere |
| 3 | -200 | 1.7 | 1.7669 / 46.9 | element 2, asphere |
| 4 | 75.03729 | 3.177 | air |  |
| 5 | -125.54845 | 1.7 | 1.497 / 81.7 | element 3 |
| 6 | 49.12256 | 1.2 | air |  |
| 7 | 47.8542 | 5.237 | 1.7552 / 27.6 | element 4 |
| 8 | -213.44096 | d8 | air |  |
| 9 | 52.27459 | 3.866 | 1.64769 / 33.7 | element 5 |
| 10 | -201.45526 | 0.1 | air |  |
| 11 | 47.6564 | 1 | 1.84666 / 23.8 | element 6 |
| 12 | 20.62433 | 4.835 | 1.60342 / 38 | element 7 |
| 13 | 51.97288 | 5.914 | air |  |
| 14 | 36.30851 | 6.943 | 1.497 / 81.7 | element 8 |
| 15 | -40.01236 | 1.4 | 1.84666 / 23.8 | element 9 |
| 16 | -69.69258 | d16 | air |  |
| 17 | infinity | 3.263 | air | stop |
| 18 | -66.13207 | 3.276 | 1.84666 / 23.8 | element 10 |
| 19 | -27.82464 | 0.125 | air |  |
| 20 | -27.46907 | 1.3 | 1.90366 / 31.3 | element 11 |
| 21 | -76.81907 | 1.5 | air |  |
| 22 | -75.57149 | 1.3 | 1.804 / 46.6 | element 12 |
| 23 | 27.59368 | 4.056 | 1.80518 / 25.4 | element 13 |
| 24 | 140.34715 | d24 | air | asphere |
| 25 | 32.39018 | 7.345 | 1.497 / 81.7 | element 14 |
| 26 | -47.59659 | 0.1 | air |  |
| 27 | 43.4708 | 8.151 | 1.497 / 81.7 | element 15 |
| 28 | -28 | 1.5 | 1.7495 / 35.2 | element 16 |
| 29 | 204.99155 | 0.5 | air |  |
| 30 | 91.74629 | 5.029 | 1.497 / 81.7 | element 17 |
| 31 | -60 | 2 | 1.8061 / 41 | element 18 |
| 32 | 738.89001 | d32 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.17818E-06 | -3.05356E-09 | -5.29641E-12 | 7.81141E-15 |
| 2 | -1 | 1.43376E-05 | -6.00725E-09 | 1.0178E-10 | -3.85607E-13 |
| 3 | 0 | -1.46582E-06 | 3.27408E-09 | 1.79731E-11 | -1.64353E-13 |
| 24 | 0 | -1.60481E-06 | 1.8552E-09 | -5.72587E-12 | 3.09532E-14 |
| 32 | 0 | 1.48992E-05 | 5.55835E-09 | 1.79775E-11 | -2.72544E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 27.863 | mm | 0.111 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.9 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 23.5 | mm | 0.094 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.595 | mm | 0.146 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.713 | mm | 0.207 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
