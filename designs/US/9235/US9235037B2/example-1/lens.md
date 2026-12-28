# Zoom lens, 8 elements, 12.24 to 41.18 mm, f/3.63 to 5.74

- lens: US9235037B2/example-1
- source: US9235037B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.24 to 41.18
- f_number: 3.63 to 5.74
- half_field_deg: 45.6 to 14.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 11 aspheric surfaces. The focal length is 12.24 to 41.18 mm at f/3.63
to 5.74, with a half field of 45.6 to 14.85 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 12.24 | 3.631 | 45.6 | 21.61 | 2.077 | 6.431 |
| 2 | 22.45 | 4.559 | 26.05 | 8.889 | 6.221 | 10.331 |
| 3 | 41.18 | 5.743 | 14.85 | 1.55 | 13.4 | 15.168 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.952 | 0.8 | 1.83481 / 42.71 | element 1 |
| 2 | 10.155 | 4.717 | air |  |
| 3 | -70.369 | 0.7 | 1.53071 / 55.69 | element 2, asphere |
| 4 | 17.346 | 0.2 | air | asphere |
| 5 | 16.108 | 2.28 | 1.63493 / 23.9 | element 3, asphere |
| 6 | 94.815 | d6 | air | asphere |
| 7 | infinity | 0 | air | stop |
| 8 | 11.597 | 2.704 | 1.72903 / 54.04 | element 4, asphere |
| 9 | -48.854 | 2.371 | air | asphere |
| 10 | 37.526 | 0.4 | 1.91082 / 35.25 | element 5 |
| 11 | 7.5 | 3.8 | 1.497 / 81.54 | element 6 |
| 12 | -17.919 | d12 | air | asphere |
| 13 | -28.586 | 0.655 | 1.53071 / 55.69 | element 7, asphere |
| 14 | 15.539 | d14 | air | asphere |
| 15 | 482.827 | 4.441 | 1.53071 / 55.69 | element 8, asphere |
| 16 | -19.757 | 14.397 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 6.3095E-05 | -5.163E-06 | 8.5489E-08 | -5.2838E-10 | 8.2E-13 |
| 4 | 0 | -8.5006E-05 | 2.3032E-06 | -8.0995E-08 | 5.8944E-10 | 9.6444E-13 |
| 5 | 0 | -1.655E-04 | 5.3129E-06 | -6.3757E-08 | 5.8933E-11 | 1.7278E-13 |
| 6 | 0 | -8.5352E-05 | -1.2738E-06 | 1.0586E-07 | -1.6152E-09 | 5.4327E-12 |
| 8 | 0 | -5.4003E-05 | -1.116E-06 | 4.8916E-08 | -1.2686E-09 | 0 |
| 9 | 0 | 8.5204E-05 | -7.2046E-07 | 2.3364E-08 | -9.2428E-10 | 0 |
| 12 | 0 | -3.9591E-05 | 3.1189E-07 | -8.0865E-09 | -2.2218E-10 | 0 |
| 13 | 0 | 1.4055E-03 | -6.9765E-05 | 2.0005E-06 | -2.4498E-08 | 0 |
| 14 | 0 | 1.512E-03 | -6.6186E-05 | 1.7698E-06 | -2.0638E-08 | 0 |
| 15 | 0 | -1.0033E-05 | 1.0004E-06 | -3.4917E-09 | -3.8383E-11 | 2.4084E-13 |
| 16 | 0 | 9.4025E-06 | -1.9232E-07 | 1.6315E-08 | -1.7709E-10 | 6.0101E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.24 | mm | 0.049 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.397 | mm | 0.0576 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.6 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 22.45 | mm | 0.0898 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.397 | mm | 0.0576 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.05 deg, position 2 | 11.15 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 41.18 | mm | 0.165 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.396 | mm | 0.0576 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.85 deg, position 3 | 11.15 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
