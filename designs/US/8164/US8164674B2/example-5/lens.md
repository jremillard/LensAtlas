# Zoom lens, 9 elements, 5.042 to 48.609 mm, f/2.91 to 6

- lens: US8164674B2/example-5
- source: US8164674B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.042 to 48.609
- f_number: 2.91 to 6
- half_field_deg: 40.35 to 4.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 9 elements and 8 aspheric surfaces. The focal
length is 5.042 to 48.609 mm at f/2.91 to 6, with a half field of 40.35 to 4.43 degrees. The table
gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.04205 | 2.90925 | 40.35 | 0.3 | 13.59226 | 2.1643 | 3.39705 | 0.38638 |
| 2 | 15.62604 | 5.05429 | 13.46 | 7.93153 | 6.47536 | 12.54888 | 1.28671 | 0.41495 |
| 3 | 48.60895 | 6 | 4.43 | 19.58684 | 0.2104 | 16.67265 | 2.48187 | 0.42959 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.8392 | 3.8776 | 1.7432 / 49.34 | element 1 |
| 2 | -30.5816 | 0.1003 | 1.63399 / 23.39 | element 2 |
| 3 | -167.1533 | d3 | air | asphere |
| 4 | 329.0172 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 6.5764 | 2.779 | air | asphere |
| 6 | -97.9563 | 1.3767 | 1.94595 / 17.98 | element 4 |
| 7 | -14.3002 | 0.7 | 1.7432 / 49.34 | element 5 |
| 8 | 118.7316 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 4.746 | 2.3447 | 1.59201 / 67.02 | element 6, asphere |
| 11 | -22.1152 | 0.101 | air | asphere |
| 12 | 6.4846 | 1.666 | 1.497 / 81.54 | element 7 |
| 13 | -6.8683 | 0.5715 | 1.62004 / 36.26 | element 8 |
| 14 | 3.2402 | d14 | air |  |
| 15 | 21.916 | 2.9514 | 1.52542 / 55.78 | element 9, asphere |
| 16 | -13.2543 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 7.0692E-06 | -7.0296E-11 | 2.8247E-10 | -3.3634E-12 | 0 |
| 4 | 0 | -2.2158E-04 | 1.5111E-05 | -7.2165E-07 | 1.5107E-08 | -1.26E-10 |
| 5 | 0 | 1.709E-05 | 1.7653E-05 | -1.7011E-07 | 1.7201E-09 | -1.1848E-09 |
| 8 | 0 | -3.9027E-04 | -4.2746E-06 | -2.0925E-07 | 1.1892E-08 | 2.1801E-10 |
| 10 | 0 | -3.4649E-04 | 2.1064E-05 | 1.581E-09 | 7.0622E-07 | -5.8766E-09 |
| 11 | 0 | 1.0885E-03 | 6.2072E-05 | -1.04E-07 | 1.5818E-06 | -2.9358E-08 |
| 15 | 0.2108 | 2.3022E-04 | -4.0382E-06 | -1.795E-07 | 0 | 0 |
| 16 | -12.6934 | 4.3373E-06 | -1.5709E-05 | 8.3094E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.04205 | mm | 0.0202 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.87698 | mm | 0.0195 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.35 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 15.62604 | mm | 0.0625 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.79519 | mm | 0.0112 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.46 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 48.60895 | mm | 0.194 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.00499 | mm | 0.0243 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.43 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- The patent lists aspheric data for surface 2 (the same as in Example 4), but surface 2 is not
  marked aspheric and only a spherical surface 2 gives the printed image height 3.83.
