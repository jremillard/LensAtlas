# Zoom lens, 13 elements, 24.72 to 67.898 mm, f/4.07 to 4.08

- lens: US12222478B2/example-6
- source: US12222478B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 67.898
- f_number: 4.07 to 4.08
- half_field_deg: 42.42 to 16.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 13 elements and 4 aspheric surfaces. The focal length is
24.72 to 67.898 mm at f/4.07 to 4.08, with a half field of 42.42 to 16.18 degrees. The table gives 3
positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.074 | 42.419 | 2.143 | 24.905 | 8.153 | 10.307 | 24.245512 |
| 2 | 50.011 | 4.107 | 22.173 | 14.848 | 6.054 | 5.745 | 4.557 | 49.372864 |
| 3 | 67.898 | 4.075 | 16.1845 | 31.406 | 3.035 | 6.556 | 2 | 55.722436 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.3804 | 2.15 | 1.84666 / 23.8 | element 1 |
| 2 | 51.0239 | 8.034 | 1.755 / 52.33 | element 2 |
| 3 | 1073.0506 | d3 | air |  |
| 4 | -787.3972 | 1.8 | 1.6555 / 46.34 | element 3 |
| 5 | 15.0217 | 8.908 | air | asphere |
| 6 | -58.2629 | 1.35 | 1.49782 / 82.57 | element 4 |
| 7 | 54.0663 | 0.1 | air |  |
| 8 | 30.9944 | 4.65 | 1.77396 / 24.31 | element 5 |
| 9 | 194.9002 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 32.883 | 3.765 | 1.68348 / 54.8 | element 6, asphere |
| 12 | -482.1664 | 0.102 | air |  |
| 13 | 20.1278 | 4.081 | 1.59319 / 67.9 | element 7 |
| 14 | -99.8071 | 1.5 | 1.76634 / 38.61 | element 8 |
| 15 | 25.2726 | 0.342 | air |  |
| 16 | 34.2431 | 2 | 1.95375 / 32.33 | element 9 |
| 17 | 14.9781 | 3.842 | 1.56992 / 38.72 | element 10 |
| 18 | 73.9677 | d18 | air |  |
| 19 | -17.5013 | 0.9 | 1.80415 / 28.31 | element 11 |
| 20 | -23.0918 | 0.1 | air |  |
| 21 | 77.9183 | 6.224 | 1.59201 / 67.02 | element 12 |
| 22 | -22.6283 | d22 | air | asphere |
| 23 | -344.2128 | 0.9 | 1.63563 / 48.44 | element 13 |
| 24 | 92.9546 | d24 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | 2.68E-05 | 3.48E-08 | 1.69E-10 | 0 |
| 11 | 0 | -9.83E-07 | -4.69E-09 | 2.28E-10 | -1.34E-12 |
| 22 | 0 | 2.57E-05 | -7.85E-09 | 1.82E-10 | -5.72E-13 |
| 24 | 0 | -2.86E-06 | 3.1E-08 | -9.24E-11 | 2.91E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 24.245 | mm | 0.097 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.419 deg, position 1 | 20.735 | mm | 0.415 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 50.011 | mm | 0.2 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.372 | mm | 0.197 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.173 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 67.898 | mm | 0.272 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.721 | mm | 0.223 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 16.1845 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_2` (calculated 21.0011), `ih_3` (calculated 21.0012): the printed height
  may be that of the image sensor, or a rounded field angle.
