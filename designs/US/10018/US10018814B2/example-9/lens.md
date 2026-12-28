# Zoom lens, 16 elements, 16.48 to 58.22 mm, f/2.88 to 4.12

- lens: US10018814B2/example-9
- source: US10018814B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 58.22
- f_number: 2.88 to 4.12
- half_field_deg: 40.8 to 13.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical device and method for
manufacturing the zoom optical system". It has 16 elements and 7 aspheric surfaces. The focal length
is 16.48 to 58.22 mm at f/2.88 to 4.12, with a half field of 40.8 to 13.8 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d20 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.88 | 40.8 | 1 | 18.736 | 3 | 2.622 | 3.371 |
| 2 | 34.64 | 4 | 22.4 | 13.429 | 5.55 | 4 | 8.667 | 13.123 |
| 3 | 58.22 | 4.12 | 13.8 | 24.874 | 0.8 | 8.4 | 16.304 | 16.343 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.45687 | 1.5 | 1.94594 / 18 | element 1 |
| 2 | 36.05142 | 7.422 | 1.804 / 46.6 | element 2 |
| 3 | 182.73858 | d3 | air |  |
| 4 | 62.21144 | 1 | 1.804 / 46.6 | element 3 |
| 5 | 11.36518 | 9.019 | air |  |
| 6 | -34.02591 | 1 | 1.72903 / 54 | element 4, asphere |
| 7 | 59.56235 | 0.635 | air | asphere |
| 8 | 53.3598 | 2.208 | 1.94594 / 18 | element 5 |
| 9 | -520.59677 | d9 | air |  |
| 10 | 48.74985 | 3.2 | 1.72903 / 54 | element 6, asphere |
| 11 | -39.98129 | 1.8 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 40.73217 | 3.6 | 1.48749 / 70.3 | element 7 |
| 14 | 55.90792 | 1 | 1.78472 / 25.6 | element 8 |
| 15 | 26.30167 | 1.2 | air |  |
| 16 | 53.91013 | 2.184 | 1.72903 / 54 | element 9, asphere |
| 17 | 14.60197 | 5.855 | 1.49782 / 82.6 | element 10 |
| 18 | -21.69065 | d18 | air |  |
| 19 | 42.13616 | 1.825 | 1.49782 / 82.6 | element 11 |
| 20 | 237.39522 | d20 | air |  |
| 21 | 47.1768 | 2.761 | 1.55332 / 71.7 | element 12, asphere |
| 22 | -706.5352 | 1.5 | air | asphere |
| 23 | -100.28754 | 1 | 1.8208 / 42.7 | element 13 |
| 24 | 23.1855 | 4.031 | air | asphere |
| 25 | 31.73237 | 3.065 | 1.59319 / 67.9 | element 14 |
| 26 | 115.97342 | 2.129 | air |  |
| 27 | 33.27145 | 4.2 | 1.48749 / 70.3 | element 15 |
| 28 | -144.40572 | d28 | air |  |
| 29 | -26.64822 | 0.9 | 1.71736 / 29.6 | element 16 |
| 30 | -33.43786 | 13.038 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -4.69588E-05 | 3.57214E-07 | -1.35769E-09 | -1.2334E-11 |
| 7 | 0 | -6.31417E-05 | 4.33769E-07 | -2.98689E-09 | 0 |
| 10 | 0 | -3.33886E-05 | -8.50862E-09 | 6.57751E-11 | -1.1013E-12 |
| 16 | 0 | 3.56341E-05 | 2.95618E-08 | 4.30018E-10 | -3.03421E-12 |
| 21 | 0 | -4.67403E-05 | -4.2918E-07 | 6.51605E-09 | -3.8005E-11 |
| 22 | 0 | -5.25513E-05 | -5.32941E-07 | 1.01564E-08 | -6.3678E-11 |
| 24 | 0 | -3.65458E-06 | 5.64899E-08 | -2.32781E-09 | 1.69874E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.038 | mm | 0.0522 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.8 deg, position 1 | 12.53 | mm | 0.251 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 34.64 | mm | 0.139 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.038 | mm | 0.0522 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 58.22 | mm | 0.233 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.038 | mm | 0.0522 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
