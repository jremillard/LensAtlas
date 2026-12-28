# Zoom lens, 18 elements, 16.4 to 34 mm, f/2.87 to 2.9

- lens: US10606047B2/example-13
- source: US10606047B2
- example: Example 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 34
- f_number: 2.87 to 2.9
- half_field_deg: 53.8 to 30.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for manufacturing variable magnification optical system". It has 18 elements
and 5 aspheric surfaces. The focal length is 16.4 to 34 mm at f/2.87 to 2.9, with a half field of
53.8 to 30.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d16 | d23 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 2.87 | 53.8 | 25.6 | 3 | 12 | 28.666 |
| 2 | 23.5 | 2.85 | 40.8 | 11.405 | 8.714 | 6.408 | 36.898 |
| 3 | 34 | 2.9 | 30.3 | 2 | 11.658 | 1.2 | 51.921 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.9892 | 3 | 1.7669 / 46.9 | element 1, asphere |
| 2 | 16.7164 | 13.914 | air | asphere |
| 3 | -200 | 1.7 | 1.7669 / 46.9 | element 2, asphere |
| 4 | 74.41837 | 3.254 | air |  |
| 5 | -113.97279 | 1.7 | 1.497 / 81.7 | element 3 |
| 6 | 51.25758 | 1.218 | air |  |
| 7 | 48.46513 | 5.22 | 1.7552 / 27.6 | element 4 |
| 8 | -196.30825 | d8 | air |  |
| 9 | 51.66521 | 3.926 | 1.64769 / 33.7 | element 5 |
| 10 | -186.59307 | 0.1 | air |  |
| 11 | 53.65429 | 1 | 1.84666 / 23.8 | element 6 |
| 12 | 20.79244 | 4.835 | 1.60342 / 38 | element 7 |
| 13 | 64.81668 | 5.699 | air |  |
| 14 | 39.17548 | 6.856 | 1.497 / 81.7 | element 8 |
| 15 | -37.89813 | 1.4 | 1.84666 / 23.8 | element 9 |
| 16 | -61.5166 | d16 | air |  |
| 17 | infinity | 3.263 | air | stop |
| 18 | -44.13789 | 1.3 | 1.90366 / 31.3 | element 10 |
| 19 | 70.52747 | 4.187 | 1.84666 / 23.8 | element 11 |
| 20 | -53.20362 | 1.5 | air |  |
| 21 | -87.8335 | 1.3 | 1.804 / 46.6 | element 12 |
| 22 | 30.11849 | 3.688 | 1.80518 / 25.4 | element 13 |
| 23 | 116.01616 | d23 | air | asphere |
| 24 | 33.04611 | 7.402 | 1.497 / 81.7 | element 14 |
| 25 | -46.18687 | 0.1 | air |  |
| 26 | 45.89714 | 8.06 | 1.497 / 81.7 | element 15 |
| 27 | -28 | 1.5 | 1.7495 / 35.2 | element 16 |
| 28 | 186.58716 | 0.5 | air |  |
| 29 | 75.28743 | 5.93 | 1.497 / 81.7 | element 17 |
| 30 | -60 | 2 | 1.8061 / 41 | element 18 |
| 31 | 605.984 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.0535E-06 | -2.11331E-09 | -6.68909E-12 | 8.48966E-15 |
| 2 | -1 | 1.45018E-05 | -7.42095E-09 | 1.15879E-10 | -4.19276E-13 |
| 3 | 0 | -1.74349E-06 | 2.25437E-09 | 1.8784E-11 | -1.7357E-13 |
| 23 | 0 | -1.8897E-06 | 2.6444E-09 | -8.43108E-12 | 3.31091E-14 |
| 31 | 0 | 1.40217E-05 | 4.02684E-09 | 2.45025E-11 | -1.1873E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 28.666 | mm | 0.115 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.8 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 23.5 | mm | 0.094 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.898 | mm | 0.148 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.921 | mm | 0.208 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
