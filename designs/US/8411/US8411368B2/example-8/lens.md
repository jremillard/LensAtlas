# Zoom lens, 14 elements, 7.503 to 14.588 mm, f/4.05

- lens: US8411368B2/example-8
- source: US8411368B2
- example: Numerical Example 8, TABLE-US-00043 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.503 to 14.588
- f_number: 4.05
- half_field_deg: 58.17 to 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 14 elements and 3 aspheric surfaces. The focal length is 7.503
to 14.588 mm at f/4.05, with a half field of 58.17 to 37.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d12 | d18 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 7.503 | 4.05212 | 58.175 | 22.7797 | 4.0409 | 2.4721 | 19.659123 |
| 2 | 10.448 | 4.05214 | 48.3024 | 10.9625 | 4.2922 | 5.2084 | 20.443936 |
| 3 | 14.588 | 4.05235 | 37.2049 | 2.4 | 4.2922 | 9.0924 | 21.392756 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.5912 | 2 | 1.8042 / 46.5 | element 1 |
| 2 | 19.6 | 6.2093 | air |  |
| 3 | 46.5259 | 2 | 1.8047 / 41 | element 2, asphere |
| 4 | 18.7138 | 3.3754 | air |  |
| 5 | 25.1217 | 1 | 1.8042 / 46.5 | element 3 |
| 6 | 18.0235 | 7.2114 | air |  |
| 7 | -34.3639 | 1 | 1.497 / 81.6 | element 4 |
| 8 | 76.376 | 2.0584 | 1.84666 / 23.8 | element 5 |
| 9 | 551.5013 | d9 | air |  |
| 10 | 157.1576 | 2.5599 | 1.62628 / 46.4 | element 6, asphere |
| 11 | -6.9504 | 0.7 | 1.71758 / 55.1 | element 7 |
| 12 | -24.7906 | d12 | air |  |
| 13 | infinity | 6 | air | stop |
| 14 | 99.2001 | 0.7 | 1.84505 / 24.2 | element 8 |
| 15 | 20.8254 | 6.7028 | 1.55487 / 64.3 | element 9 |
| 16 | -20.278 | 0.2 | air |  |
| 17 | 21.9882 | 1.8134 | 1.72799 / 28.1 | element 10 |
| 18 | 89.5592 | d18 | air |  |
| 19 | -49.6105 | 1.8835 | 1.497 / 81.6 | element 11, asphere |
| 20 | -16.0908 | 0.2 | air |  |
| 21 | -36.2552 | 0.7 | 1.497 / 81.6 | element 12 |
| 22 | -50.0865 | 1 | 1.82611 / 25.3 | element 13 |
| 23 | 16.1832 | 1.1523 | air |  |
| 24 | 41.3055 | 3.1368 | 1.4889 / 70.3 | element 14 |
| 25 | -21.0864 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.56544E-05 | 1.56679E-08 | 1.10484E-10 | -6.49881E-13 | 1.43574E-15 |
| 10 | 0 | -1.0396E-06 | -1.13322E-07 | 4.24478E-08 | 0 | 0 |
| 19 | 0 | -6.89822E-05 | -4.22724E-07 | 6.04668E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.503 | mm | 0.03 | printed | TABLE-US-00043 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.65911 | mm | 0.0786 | printed | TABLE-US-00043 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 58.175 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00043 or the text next to it |
| f_2 | focal length | position 2 | 10.448 | mm | 0.0418 | printed | TABLE-US-00043 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.44391 | mm | 0.0818 | printed | TABLE-US-00043 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 48.3024 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00043 or the text next to it |
| f_3 | focal length | position 3 | 14.588 | mm | 0.0584 | printed | TABLE-US-00043 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 21.39269 | mm | 0.0856 | printed | TABLE-US-00043 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 37.2049 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00043 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
