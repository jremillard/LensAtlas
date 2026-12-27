# Zoom lens, 16 elements, 16.48 to 58.2 mm, f/2.88 to 4.12

- lens: US10018814B2/example-11
- source: US10018814B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 58.2
- f_number: 2.88 to 4.12
- half_field_deg: 40.8 to 13.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical device and method for
manufacturing the zoom optical system". It has 16 elements and 7 aspheric surfaces. The focal length
is 16.48 to 58.2 mm at f/2.88 to 4.12, with a half field of 40.8 to 13.8 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d20 | d22 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.88 | 40.8 | 1 | 18.408 | 3 | 2.759 | 1.7 | 13.054 |
| 2 | 34.55 | 4 | 22.4 | 13.61 | 5.666 | 4.809 | 5.833 | 1.633 | 22.464 |
| 3 | 58.2 | 4.12 | 13.8 | 25 | 0.8 | 11.304 | 6.177 | 1.5 | 28.774 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.30855 | 1.5 | 1.94594 / 18 | element 1 |
| 2 | 37.33284 | 7.071 | 1.804 / 46.6 | element 2 |
| 3 | 216.54215 | d3 | air |  |
| 4 | 61.38788 | 1 | 1.804 / 46.6 | element 3 |
| 5 | 11.65182 | 9.233 | air |  |
| 6 | -32.14862 | 1 | 1.72903 / 54 | element 4, asphere |
| 7 | 74.53588 | 1.024 | air | asphere |
| 8 | 60.50694 | 2.193 | 1.94594 / 18 | element 5 |
| 9 | -258.79475 | d9 | air |  |
| 10 | 46.01441 | 3.2 | 1.72903 / 54 | element 6, asphere |
| 11 | -56.40981 | 1.8 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 29.53961 | 2.255 | 1.5186 / 69.9 | element 7 |
| 14 | 62.01786 | 1 | 1.78472 / 25.6 | element 8 |
| 15 | 28.20544 | 1.2 | air |  |
| 16 | 55.69244 | 0.9 | 1.72903 / 54 | element 9, asphere |
| 17 | 15.23446 | 7.773 | 1.49782 / 82.6 | element 10 |
| 18 | -19.05606 | d18 | air |  |
| 19 | 36.98318 | 1.625 | 1.49782 / 82.6 | element 11 |
| 20 | 105.10268 | d20 | air |  |
| 21 | 43.20902 | 2.199 | 1.55332 / 71.7 | element 12, asphere |
| 22 | 1751.4052 | d22 | air | asphere |
| 23 | -171.60024 | 1 | 1.8208 / 42.7 | element 13 |
| 24 | 17.59425 | 2.4 | air | asphere |
| 25 | 26.33835 | 2.542 | 1.48749 / 70.3 | element 14 |
| 26 | 72.49985 | 3.966 | air |  |
| 27 | 25.1267 | 4.2 | 1.48749 / 70.3 | element 15 |
| 28 | 221.49212 | 0.92 | air |  |
| 29 | -248.05584 | 0.9 | 1.71736 / 29.6 | element 16 |
| 30 | 676.75372 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 1 | -5.77765E-05 | 3.44287E-07 | -6.22102E-10 | -1.57242E-11 |
| 7 | 1 | -6.99357E-05 | 4.62841E-07 | -2.7406E-09 | 0 |
| 10 | 1 | -2.68855E-05 | -4.61691E-08 | 5.50569E-11 | -1.70214E-12 |
| 16 | 1 | 1.11787E-05 | 5.00773E-08 | 1.88833E-10 | -7.71465E-15 |
| 21 | 1 | -5.10052E-05 | -6.0211E-07 | 6.11612E-09 | -6.10307E-11 |
| 22 | 1 | -6.30677E-05 | -4.65571E-07 | 4.57749E-09 | -4.89754E-11 |
| 24 | 1 | -1.61208E-06 | -1.18039E-07 | 4.93252E-10 | 5.31842E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.054 | mm | 0.0522 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.8 deg, position 1 | 12.54 | mm | 0.251 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 34.55 | mm | 0.138 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.464 | mm | 0.0899 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 58.2 | mm | 0.233 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 28.774 | mm | 0.115 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih_1`
  (calculated 12.8441). The patent means something else, or the number was misread.
