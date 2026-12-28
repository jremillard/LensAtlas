# Zoom lens, 17 elements, 56.14 to 294.25 mm, f/4.6 to 5.88

- lens: US8339713B2/example-4
- source: US8339713B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.14 to 294.25
- f_number: 4.6 to 5.88
- half_field_deg: 14.71 to 2.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing zoom optical system". It has 17 elements with spherical surfaces only. The focal
length is 56.14 to 294.25 mm at f/4.6 to 5.88, with a half field of 14.71 to 2.78 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d23 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 56.14 | 4.6 | 14.71 | 3.6 | 41.36 | 8.52 | 39.819051 |
| 2 | 132.11 | 4.88 | 6.11 | 41.44 | 24.57 | 7.48 | 46.931068 |
| 3 | 294.25 | 5.88 | 2.78 | 53.94 | 2.4 | 6.53 | 70.894791 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 258.8905 | 4.4 | 1.5168 / 64.11 | element 1 |
| 2 | -258.8904 | 0.2 | air |  |
| 3 | 72.4673 | 2 | 1.78472 / 25.68 | element 2 |
| 4 | 50.2501 | 8.2 | 1.497 / 81.54 | element 3 |
| 5 | 562.3991 | d5 | air |  |
| 6 | -509.8829 | 1.2 | 1.741 / 52.67 | element 4 |
| 7 | 19.4327 | 3.82 | 1.84666 / 23.78 | element 5 |
| 8 | 42.4448 | 3.4 | air |  |
| 9 | -46.2794 | 1.2 | 1.804 / 46.57 | element 6 |
| 10 | 25460.037 | d10 | air |  |
| 11 | infinity | 1.8 | air | stop |
| 12 | 66.5953 | 3.1 | 1.6968 / 55.52 | element 7 |
| 13 | -104.3847 | 0.2 | air |  |
| 14 | 49.3992 | 3.1 | 1.6968 / 55.52 | element 8 |
| 15 | 113.9473 | 0.7 | air |  |
| 16 | 41.9307 | 4.8 | 1.497 / 81.54 | element 9 |
| 17 | -61.1741 | 1.2 | 1.90366 / 31.27 | element 10 |
| 18 | 38.7947 | 0.2 | air |  |
| 19 | 26.214 | 4.6 | 1.48749 / 70.4 | element 11 |
| 20 | -284.9611 | 12.28 | air |  |
| 21 | 454.0768 | 1 | 1.741 / 52.67 | element 12 |
| 22 | 16.3073 | 2.13 | 1.90366 / 31.27 | element 13 |
| 23 | 28.3236 | d23 | air |  |
| 24 | 47.4889 | 4.5 | 1.68893 / 31.07 | element 14 |
| 25 | -33.4264 | 1 | 1.74397 / 44.85 | element 15 |
| 26 | -75.4536 | 4.03 | air |  |
| 27 | -26.4241 | 4 | 1.48749 / 70.4 | element 16 |
| 28 | -15.737 | 1 | 1.801 / 34.96 | element 17 |
| 29 | -37.0102 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.14 | mm | 0.225 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.81 | mm | 0.159 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.71 deg, position 1 | 14.5 | mm | 0.29 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 132.11 | mm | 0.528 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.93 | mm | 0.188 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 294.25 | mm | 1.18 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.87 | mm | 0.283 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
