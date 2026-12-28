# Zoom lens, 10 elements, 14.49 to 40.529 mm, f/3.64 to 5.82

- lens: US8786958B2/embodiment-1
- source: US8786958B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.529
- f_number: 3.64 to 5.82
- half_field_deg: 41.02 to 14.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 10 elements and 8 aspheric surfaces. The focal length is 14.49
to 40.529 mm at f/3.64 to 5.82, with a half field of 41.02 to 14.88 degrees. The table gives 3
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
| 1 | 14.49 | 3.64041 | 41.0208 | 17.5987 | 1.7513 | 5.6647 | 14.198694 |
| 2 | 24.2337 | 5.61725 | 24.5065 | 6.8877 | 6.2454 | 6.3373 | 14.198045 |
| 3 | 40.5294 | 5.82446 | 14.8761 | 0.6 | 13.2385 | 8.0798 | 14.196437 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.5157 | 0.65 | 1.91082 / 35.2 | element 1 |
| 2 | 8.511 | 5.2588 | air |  |
| 3 | -16.6836 | 0.4 | 1.5825 / 59.4 | element 2, asphere |
| 4 | -1000 | 0.2 | air | asphere |
| 5 | 34.4351 | 1.2946 | 1.94595 / 18 | element 3 |
| 6 | 258.9052 | d6 | air |  |
| 7 | 11.9534 | 2.2379 | 1.772 / 50 | element 4, asphere |
| 8 | -77.3543 | 1 | air | asphere |
| 9 | infinity | 2.1917 | air | stop |
| 10 | 79.8159 | 0.6364 | 1.8061 / 33.3 | element 5 |
| 11 | 7.0348 | 2.7867 | 1.497 / 81.6 | element 6 |
| 12 | -22.5239 | 1.2 | air |  |
| 13 | 38.6024 | 1.2087 | 1.53172 / 48.8 | element 7 |
| 14 | -132.9927 | d14 | air |  |
| 15 | -2019.5775 | 0.5 | 1.854 / 40.4 | element 8, asphere |
| 16 | 13.3591 | d16 | air | asphere |
| 17 | -35.4891 | 1.1957 | 1.54 / 56 | element 9, asphere |
| 18 | -32.1874 | 0.2 | air | asphere |
| 19 | 27.4599 | 2.8946 | 1.7495 / 35 | element 10 |
| 20 | -1000 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.14496E-04 | -2.63339E-06 | -1.86254E-07 | 8.36834E-09 | -1.39484E-10 | 8.35994E-13 |
| 4 | 0 | 3.22844E-05 | -1.61516E-06 | -2.58608E-07 | 1.09855E-08 | -1.82742E-10 | 1.12056E-12 |
| 7 | 0 | -5.65218E-05 | 2.07615E-06 | -9.76031E-08 | 1.35207E-09 | 0 | 0 |
| 8 | 0 | 4.73316E-05 | 1.53465E-06 | -8.63661E-08 | 1.29651E-09 | 0 | 0 |
| 15 | 0 | 1E-04 | -3.79078E-07 | -2.55568E-07 | 7.54488E-09 | 0 | 0 |
| 16 | 0 | 1.18051E-04 | 8.72304E-07 | -3.47167E-07 | 8.65929E-09 | 0 | 0 |
| 17 | 0 | 2.89636E-05 | 3.33635E-06 | -2.98315E-08 | 1.60127E-10 | -1.19995E-11 | 1.291E-13 |
| 18 | 0 | -3.29778E-06 | 3.33279E-06 | -6.91825E-08 | 1.49414E-09 | -2.5823E-11 | 1.63269E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.49 | mm | 0.058 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.1991 | mm | 0.0568 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.0208 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24.2337 | mm | 0.0969 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.1988 | mm | 0.0568 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.5065 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 40.5294 | mm | 0.162 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.19808 | mm | 0.0568 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.8761 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
