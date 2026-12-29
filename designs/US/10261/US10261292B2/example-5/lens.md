# Zoom lens, 19 elements, 51.6 to 120 mm, f/4.5 to 5.68

- lens: US10261292B2/example-5
- source: US10261292B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.6 to 120
- f_number: 4.5 to 5.68
- half_field_deg: 15.95 to 6.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical device, and
method for producing variable power optical system". It has 19 elements and 3 aspheric surfaces. The
focal length is 51.6 to 120 mm at f/4.5 to 5.68, with a half field of 15.95 to 6.88 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.25.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d13 | d18 | d33 |
|---|---|---|---|---|---|---|
| 1 | 51.6 | 4.5 | 15.95 | 3.13 | 34.86 | 38.578826 |
| 2 | 75 | 4.95 | not given | 11.86 | 19.77 | 44.950323 |
| 3 | 120 | 5.68 | 6.885 | 20.49 | 0.98 | 55.137838 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.37 | 1.77 | 1.58913 / 61.22 | element 1 |
| 2 | 25.55 | 0.14 | 1.56093 / 36.64 | element 2 |
| 3 | 22.64 | 10.45 | air | asphere |
| 4 | 33.65 | 4.2 | 1.78472 / 25.64 | element 3 |
| 5 | 108.02 | 5.95 | air |  |
| 6 | -72.08 | 0.14 | 1.56093 / 36.64 | element 4, asphere |
| 7 | -71.27 | 1.26 | 1.801 / 34.92 | element 5 |
| 8 | 110.38 | 2.3 | air |  |
| 9 | 44.75 | 4.9 | 1.62299 / 58.12 | element 6, asphere |
| 10 | -86.43 | 0.07 | air |  |
| 11 | 68.16 | 1.29 | 1.79504 / 28.69 | element 7 |
| 12 | 22.79 | 5.25 | 1.56883 / 56 | element 8 |
| 13 | -263.29 | d13 | air |  |
| 14 | -113.39 | 1.01 | 1.6968 / 55.52 | element 9 |
| 15 | 33.66 | 3.15 | 1.80809 / 22.74 | element 10 |
| 16 | 86.78 | 1.26 | air |  |
| 17 | -92.18 | 1.01 | 1.59319 / 67.9 | element 11 |
| 18 | 88.17 | d18 | air |  |
| 19 | infinity | 1.05 | air | stop |
| 20 | 32.69 | 2.8 | 1.49782 / 82.57 | element 12 |
| 21 | -76.88 | 0.07 | air |  |
| 22 | 34.97 | 3.5 | 1.49782 / 82.57 | element 13 |
| 23 | -47.1 | 0.99 | 1.902 / 25.26 | element 14 |
| 24 | 171.3 | 12.37 | air |  |
| 25 | 45.45 | 3.15 | 1.902 / 25.26 | element 15 |
| 26 | -29.37 | 1.05 | 1.741 / 52.77 | element 16 |
| 27 | 75.5 | 2.46 | air |  |
| 28 | -142.87 | 1.05 | 2.00069 / 25.46 | element 17 |
| 29 | 28.85 | 2.52 | air |  |
| 30 | 41.95 | 3.15 | 1.85026 / 32.35 | element 18 |
| 31 | -51.42 | 5.44 | air |  |
| 32 | -19.72 | 0.99 | 1.79504 / 28.69 | element 19 |
| 33 | -41.86 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 4.66545E-06 | 2.95477E-10 | -1.58425E-12 | 3.14972E-16 |
| 6 | -1 | -6.8586E-07 | -9.09798E-10 | -7.61112E-12 | 1.75584E-14 |
| 9 | -1 | -9.29035E-07 | -1.42403E-10 | 3.682E-12 | -6.17569E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.6 | mm | 0.206 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.56 | mm | 0.154 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.95 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 75 | mm | 0.3 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.93 | mm | 0.18 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 120 | mm | 0.48 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.08 | mm | 0.22 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.885 deg, position 3 | 14.25 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 14.25 mm at position 2: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih_1` (calculated 14.7623): Y=14.25 is the sensor height; f*tan(15.95) = 14.75
  at wide, the difference is barrel distortion.
- **Doubtful value** `ih_3` (calculated 14.762): the printed height is that without distortion.
- Field: the plots of the patent are labelled up to this height for every position.
