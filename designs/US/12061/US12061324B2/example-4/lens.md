# Zoom lens, 19 elements, 24.72 to 194.001 mm, f/4.12 to 7.75

- lens: US12061324B2/example-4
- source: US12061324B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 194.001
- f_number: 4.12 to 7.75
- half_field_deg: 42.99 to 6.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 19 elements and 3 aspheric surfaces. The focal length is
24.72 to 194.001 mm at f/4.12 to 7.75, with a half field of 42.99 to 6.09 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d22 | d28 | d31 | d35 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.12 | 42.989 | 1.982 | 19.455 | 13.005 | 4.951 | 9.993 | 11.865761 |
| 2 | 50 | 5.578 | 22.4015 | 18.089 | 11.059 | 6.692 | 4.074 | 17.182 | 21.704871 |
| 3 | 194.001 | 7.747 | 6.088 | 56.429 | 1.14 | 1.483 | 1.9 | 24.566 | 38.744632 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 185.3967 | 1.7 | 1.90366 / 31.27 | element 1 |
| 2 | 76.4658 | 0.861 | air |  |
| 3 | 79.2648 | 6.196 | 1.59319 / 67.9 | element 2 |
| 4 | -565.1192 | 0.1 | air |  |
| 5 | 63.4542 | 5.498 | 1.59319 / 67.9 | element 3 |
| 6 | 434.752 | d6 | air |  |
| 7 | 203.0144 | 1.1 | 1.90265 / 35.72 | element 4 |
| 8 | 19.0695 | 5.142 | air |  |
| 9 | -53.0168 | 1 | 1.755 / 52.33 | element 5 |
| 10 | 58.983 | 0.511 | air |  |
| 11 | 37.1672 | 3.158 | 1.92286 / 20.88 | element 6 |
| 12 | -70.2226 | 0.694 | air |  |
| 13 | -33.5789 | 0.903 | 1.816 / 46.59 | element 7 |
| 14 | -1345.0135 | d14 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 40.4485 | 2.345 | 1.90265 / 35.72 | element 8 |
| 17 | -316.9876 | 0.605 | air |  |
| 18 | 35.7084 | 1 | 2.001 / 29.12 | element 9 |
| 19 | 20.4929 | 3.549 | 1.57957 / 53.74 | element 10 |
| 20 | -74.8633 | 1.41 | air |  |
| 21 | -37.1621 | 1.047 | 1.95375 / 32.33 | element 11 |
| 22 | -418.7741 | d22 | air |  |
| 23 | 37.795 | 4.737 | 1.83481 / 42.73 | element 12 |
| 24 | -37.795 | 1.004 | 1.90366 / 31.27 | element 13 |
| 25 | -353.8092 | 0.1 | air |  |
| 26 | 31.0587 | 3.102 | 1.95375 / 32.33 | element 14 |
| 27 | 15.3554 | 8.795 | 1.4971 / 81.49 | element 15 |
| 28 | -42.9035 | d28 | air | asphere |
| 29 | 474.2451 | 3.208 | 1.84666 / 23.8 | element 16 |
| 30 | -34.6812 | 1.002 | 1.85135 / 40.13 | element 17 |
| 31 | 31.3806 | d31 | air | asphere |
| 32 | -17.6975 | 1.4 | 1.68348 / 54.8 | element 18 |
| 33 | -23.2609 | 0.1 | air | asphere |
| 34 | 1014.6406 | 2.7385 | 1.68376 / 37.57 | element 19 |
| 35 | -99.7136 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 28 | 0 | 2.96E-05 | -1.43E-07 | 1.92E-09 | -1.38E-11 | 3.3122E-14 |
| 31 | 0 | -5.38E-06 | 1.47E-07 | -2.09E-09 | 1.45E-11 | -3.5486E-14 |
| 33 | 0 | -2.59E-06 | -1.89E-08 | 8.54E-11 | -2.37E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.869 | mm | 0.0475 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.989 deg, position 1 | 21.379 | mm | 0.428 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.707 | mm | 0.0868 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 194.001 | mm | 0.776 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.749 | mm | 0.155 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
