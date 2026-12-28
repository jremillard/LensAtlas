# Zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82

- lens: US8611019B2/embodiment-2
- source: US8611019B2
- example: Embodiment 2, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.53
- f_number: 3.64 to 5.82
- half_field_deg: 40.59 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 9 elements and 11 aspheric surfaces. The focal length is 14.49
to 40.53 mm at f/3.64 to 5.82, with a half field of 40.59 to 14.7 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4901 | 3.64081 | 40.5875 | 17.8921 | 1.9455 | 5.0392 | 14.198367 |
| 2 | 24.2339 | 5.30486 | 24.2052 | 6.8972 | 8.0042 | 5.1016 | 14.197927 |
| 3 | 40.5297 | 5.82465 | 14.7045 | 0.6 | 17.2454 | 7.0316 | 14.19646 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1182.9918 | 0.8 | 1.772 / 50 | element 1, asphere |
| 2 | 9.8626 | 3.7899 | air | asphere |
| 3 | 15.5744 | 1.7426 | 2.0017 / 20.6 | element 2, asphere |
| 4 | 23.531 | d4 | air | asphere |
| 5 | 10.9717 | 2.3347 | 1.69385 / 53.1 | element 3, asphere |
| 6 | -46.7463 | 1.3858 | air | asphere |
| 7 | infinity | 2 | air | stop |
| 8 | 80.7697 | 0.4 | 1.85026 / 32.3 | element 4 |
| 9 | 6.7699 | 2.7255 | 1.497 / 81.6 | element 5 |
| 10 | -14.4416 | 0.5 | air |  |
| 11 | -55.0692 | 1.1761 | 1.81 / 41 | element 6, asphere |
| 12 | -22.162 | 0.3 | 1.48749 / 70.4 | element 7 |
| 13 | 44.2894 | d13 | air |  |
| 14 | 1000 | 0.6 | 1.772 / 50 | element 8, asphere |
| 15 | 15.3876 | d15 | air | asphere |
| 16 | 39.2079 | 3.7385 | 1.854 / 40.4 | element 9, asphere |
| 17 | -46.8985 | d17 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.16616E-04 | -1.38234E-06 | 4.73937E-09 | -3.50222E-12 |
| 2 | 0 | -4.22393E-05 | 1.37632E-06 | -2.56086E-08 | -5.90837E-11 |
| 3 | 0 | -2.71218E-04 | 1.46041E-06 | 0 | 0 |
| 4 | 0 | -2.53967E-04 | 1.04442E-06 | 0 | 0 |
| 5 | 0 | -6.10941E-05 | -5.00881E-08 | 0 | 0 |
| 6 | 0 | 8.03906E-05 | -3.33192E-07 | 1.47634E-08 | -2.38817E-10 |
| 11 | 0 | -1.28225E-05 | -7.75636E-07 | 1.1604E-07 | -3.38437E-09 |
| 14 | 0 | -2.06078E-04 | 1.24914E-07 | 0 | 0 |
| 15 | 0 | -1.99722E-04 | 1.55812E-07 | 0 | 0 |
| 16 | 0 | -2.26025E-05 | 1.79648E-07 | -1.0613E-09 | 3.25934E-12 |
| 17 | 0 | -3.48646E-05 | 1.34307E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4901 | mm | 0.058 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.5875 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 24.2339 | mm | 0.0969 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 40.5297 | mm | 0.162 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
