# Zoom lens, 17 elements, 16.4 to 34 mm, f/2.87 to 2.86

- lens: US10606047B2/example-4
- source: US10606047B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 34
- f_number: 2.87 to 2.86
- half_field_deg: 53.8 to 30.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for manufacturing variable magnification optical system". It has 17 elements
and 5 aspheric surfaces. The focal length is 16.4 to 34 mm at f/2.87 to 2.86, with a half field of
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
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d15 | d23 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 2.87 | 53.8 | 28.962 | 3.148 | 12.502 | 27.995 |
| 2 | 24.5 | 2.89 | 39.5 | 11.435 | 10.508 | 5.922 | 37.306 |
| 3 | 34 | 2.86 | 30.3 | 2 | 13.742 | 1.2 | 50.547 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.26471 | 3 | 1.7669 / 46.9 | element 1, asphere |
| 2 | 16.7164 | 12.506 | air | asphere |
| 3 | -100.68692 | 1.7 | 1.7669 / 46.9 | element 2, asphere |
| 4 | 294.38156 | 2.036 | air |  |
| 5 | -112.13035 | 1.7 | 1.497 / 81.7 | element 3 |
| 6 | 85.46589 | 1.795 | air |  |
| 7 | 62.15225 | 4.834 | 1.7552 / 27.6 | element 4 |
| 8 | -152.76455 | d8 | air |  |
| 9 | 51.34147 | 5.247 | 1.57957 / 53.7 | element 5 |
| 10 | -148.40876 | 0.1 | air |  |
| 11 | 52.00686 | 1.4 | 1.84666 / 23.8 | element 6 |
| 12 | 20.66855 | 4.835 | 1.60342 / 38 | element 7 |
| 13 | 70.71894 | 6.055 | air |  |
| 14 | 43.27867 | 4.209 | 1.497 / 81.7 | element 8 |
| 15 | -204.02511 | d15 | air |  |
| 16 | infinity | 3.263 | air | stop |
| 17 | -48.97633 | 1 | 1.804 / 46.6 | element 9 |
| 18 | -483.4784 | 0.1 | air |  |
| 19 | 123.6866 | 2.687 | 1.84666 / 23.8 | element 10 |
| 20 | -137.51585 | 2 | air |  |
| 21 | -144.72303 | 1 | 1.804 / 46.6 | element 11 |
| 22 | 31.48383 | 3.234 | 1.80518 / 25.4 | element 12 |
| 23 | 87.19368 | d23 | air | asphere |
| 24 | 29.45649 | 7.615 | 1.497 / 81.7 | element 13 |
| 25 | -43.56074 | 0.1 | air |  |
| 26 | 57.11501 | 6.954 | 1.5168 / 63.9 | element 14 |
| 27 | -29.4669 | 2 | 1.902 / 25.3 | element 15 |
| 28 | 475.53687 | 5.53 | 1.58144 / 41 | element 16 |
| 29 | -30.77992 | 0.113 | air |  |
| 30 | -30.54254 | 2 | 1.80604 / 40.7 | element 17 |
| 31 | -129.81226 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.21819E-09 | 2.61986E-09 | -6.79605E-12 | 7.09724E-15 |
| 2 | -1 | 5.03399E-06 | 1.70596E-10 | 4.14609E-11 | -1.35933E-13 |
| 3 | 0 | -3.36707E-06 | -3.5858E-09 | 1.66952E-11 | -1.07642E-13 |
| 23 | 0 | -2.16204E-06 | -4.20097E-10 | 7.89073E-13 | 2.88415E-14 |
| 31 | 0 | 1.52012E-05 | 1.66306E-08 | -6.37611E-12 | 6.87116E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 27.995 | mm | 0.112 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.8 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 24.5 | mm | 0.098 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.306 | mm | 0.149 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.547 | mm | 0.202 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
