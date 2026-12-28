# Zoom lens, 8 elements, 5.242 to 12.221 mm, f/2.07 to 2.86

- lens: US8446520B2/embodiment-3
- source: US8446520B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.242 to 12.221
- f_number: 2.07 to 2.86
- half_field_deg: 45.28 to 20.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 5 aspheric surfaces. The focal length is 5.242 to 12.221 mm at f/2.07 to 2.86,
with a half field of 45.28 to 20.97 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.242 | 2.07092 | 45.2836 | 21.0288 | 5.7474 | 4.3088 | 4.2712 | 0.883415 |
| 2 | 8.0004 | 2.40703 | 31.1674 | 8.8031 | 4.9089 | 5.5978 | 5.8264 | 0.881216 |
| 3 | 12.2208 | 2.86353 | 20.9682 | 1.5 | 2.9 | 7.1913 | 8.4646 | 0.873095 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.475 | 1.85 | 1.68966 / 53 | element 1 |
| 2 | 7.496 | 4.875 | air | asphere |
| 3 | 13.062 | 1.55 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 16.139 | d4 | air |  |
| 5 | 10.441 | 1.811 | 1.8047 / 41 | element 3, asphere |
| 6 | -28.713 | 0.3 | air |  |
| 7 | -30.994 | 0.7 | 1.8061 / 33.3 | element 4 |
| 8 | 12.274 | d8 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 10.047 | 2.6 | 1.68863 / 52.8 | element 5, asphere |
| 11 | -55.914 | 0.3 | air |  |
| 12 | 14.286 | 1.53 | 1.883 / 40.8 | element 6 |
| 13 | -14.493 | 0.4 | 1.72825 / 28.3 | element 7 |
| 14 | 6.37 | d14 | air |  |
| 15 | 14.84 | 1.527 | 1.51443 / 63.3 | element 8 |
| 16 | -66.892 | d16 | air | asphere |
| 17 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -2.38335 | 5.13474E-04 | -3.40371E-06 | 2.93983E-08 | -7.99911E-11 | 0 |
| 3 | 0 | -3.1044E-07 | 5.90876E-09 | 0 | 0 | 0 |
| 5 | -0.511546 | -3.37256E-06 | -2.47048E-06 | 1.54019E-07 | -4.29662E-09 | 0 |
| 10 | 0.183293 | -2.87629E-04 | 5.82833E-06 | -6.20443E-07 | 1.88935E-08 | 0 |
| 16 | 0 | 5.68928E-05 | 1.42306E-05 | -1.7217E-06 | 8.29689E-08 | -1.47E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.242 | mm | 0.021 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88341 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.2836 deg, position 1 | 4.57 | mm | 0.0914 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 8.0004 | mm | 0.032 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.88121 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 31.1674 deg, position 2 | 4.57 | mm | 0.0914 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 12.2208 | mm | 0.0489 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87308 | mm | 0.00611 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 20.9682 deg, position 3 | 4.57 | mm | 0.0914 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
