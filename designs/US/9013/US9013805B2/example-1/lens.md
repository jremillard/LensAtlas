# Zoom lens, 18 elements, 18.386 to 266.596 mm, f/3.55 to 6.65

- lens: US9013805B2/example-1
- source: US9013805B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.386 to 266.596
- f_number: 3.55 to 6.65
- half_field_deg: 38.13 to 2.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 18
elements and 5 aspheric surfaces. The focal length is 18.386 to 266.596 mm at f/3.55 to 6.65, with a
half field of 38.13 to 2.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d24 | d33 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.386 | 3.55 | 38.135 | 1.089 | 41.41 | 14.178 | 34.007 | 2.00121 |
| 2 | 70.012 | 5.21 | 10.845 | 34.831 | 18.41 | 7.378 | 64.958 | 2.003604 |
| 3 | 266.596 | 6.65 | 2.905 | 59.665 | 3.475 | 3.491 | 85.997 | 2.006149 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.3686 | 1.65 | 1.84661 / 23.9 | element 1 |
| 2 | 61.5869 | 9.21 | 1.497 / 81.5 | element 2 |
| 3 | -84254.3362 | 0.2 | air |  |
| 4 | 67.2499 | 5.14 | 1.618 / 63.3 | element 3 |
| 5 | 191.299 | d5 | air |  |
| 6 | 133.9024 | 1.25 | 1.883 / 40.8 | element 4 |
| 7 | 18.3386 | 8.239 | air |  |
| 8 | -55.2416 | 0.2 | 1.52771 / 41.8 | element 5, asphere |
| 9 | -55.7648 | 1 | 1.83481 / 42.7 | element 6 |
| 10 | 62.5699 | 0.749 | air |  |
| 11 | 38.6488 | 5.85 | 1.80809 / 22.8 | element 7 |
| 12 | -38.4249 | 0.32 | air |  |
| 13 | -34.1419 | 1 | 1.755 / 52.3 | element 8 |
| 14 | 107.7468 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 35.3365 | 3.457 | 1.58267 / 46.4 | element 9 |
| 17 | -51.8449 | 0.776 | air |  |
| 18 | 29.0763 | 4.74 | 1.497 / 81.5 | element 10 |
| 19 | -32.2045 | 1 | 1.90366 / 31.3 | element 11 |
| 20 | 222.8475 | 2.573 | air |  |
| 21 | -62.5586 | 1.5 | 1.80348 / 40.4 | element 12, asphere |
| 22 | 24.1648 | 0.5 | air |  |
| 23 | 25.7957 | 2.665 | 1.84661 / 23.9 | element 13 |
| 24 | 70.6543 | d24 | air |  |
| 25 | 47.9627 | 4.569 | 1.5156 / 63.1 | element 14, asphere |
| 26 | -43.6871 | 1.842 | air | asphere |
| 27 | 44.4536 | 0.9 | 1.92286 / 20.9 | element 15 |
| 28 | 23.2918 | 6.186 | 1.51742 / 52.4 | element 16 |
| 29 | -51.6319 | 2.196 | air |  |
| 30 | -207.5064 | 2.917 | 1.84661 / 23.9 | element 17 |
| 31 | -35.5402 | 0.49 | air |  |
| 32 | -37.9961 | 1.5 | 1.80348 / 40.4 | element 18, asphere |
| 33 | 57.3972 | d33 | air |  |
| 34 | infinity | 3.7 | 1.5168 / 64.2 |  |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | -0.4480528 | 0 | 3.229389E-06 | 0 | -5.366086E-09 | 0 | 4.389442E-12 | 0 |
| 21 | 0 | -9.836083E-06 | 1.02486E-05 | -6.414006E-07 | 2.854403E-08 | 2.717068E-09 | -7.349497E-11 | -1.713001E-11 |
| 25 | 0 | 2.357053E-05 | -1.747715E-05 | -3.023556E-07 | 1.881154E-07 | -2.500011E-08 | 1.24163E-09 | -2.830553E-13 |
| 26 | 0 | 9.831502E-06 | 3.822113E-07 | 4.572721E-09 | -5.792114E-10 | -7.093749E-11 | -5.303579E-12 | -2.793898E-13 |
| 32 | 0 | -1.07422E-05 | 1.278697E-07 | -3.028724E-07 | -3.683762E-09 | 2.619424E-09 | 7.71093E-11 | -2.597491E-11 |

| surface | A10 |
|---|---|
| 8 | 6.074069E-14 |
| 21 | 6.326875E-13 |
| 25 | -1.370514E-12 |
| 26 | -4.437006E-15 |
| 32 | 1.073806E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.386 | mm | 0.0735 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 70.012 | mm | 0.28 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 266.596 | mm | 1.07 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
