# Zoom lens, 13 elements, 12.253 to 146.736 mm, f/3.9 to 6.2

- lens: US9052496B2/example-6
- source: US9052496B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.253 to 146.736
- f_number: 3.9 to 6.2
- half_field_deg: 42.25 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS IMAGING CORP. from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 10 aspheric surfaces. The focal length is 12.253 to 146.736 mm at
f/3.9 to 6.2, with a half field of 42.25 to 4.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 12.253 | 3.9 | 42.25 | 0.5 | 30.131 | 1.852 | 1.792 |
| 2 | 34.01 | 5.5 | 17.65 | 18.216 | 15.295 | 3.902 | 17.765 |
| 3 | 146.736 | 6.2 | 4.2 | 50.139 | 1.2 | 7.988 | 21.173 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.869 | 1.4 | 2.001 / 29.13 | element 1 |
| 2 | 41.489 | 6.5 | 1.497 / 81.61 | element 2 |
| 3 | 385.67 | 0.1 | air |  |
| 4 | 55.99 | 3.651 | 1.497 / 81.61 | element 3 |
| 5 | 183.826 | d5 | air |  |
| 6 | 133.074 | 1.2 | 1.883 / 40.76 | element 4 |
| 7 | 13 | 6.752 | air |  |
| 8 | -22.448 | 1.1 | 1.72903 / 54.04 | element 5, asphere |
| 9 | 78.775 | 0.3 | air | asphere |
| 10 | 50.097 | 2.524 | 1.94595 / 17.98 | element 6 |
| 11 | -118.907 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 10.006 | 3.182 | 1.497 / 81.54 | element 7, asphere |
| 14 | 50.035 | 3.296 | air | asphere |
| 15 | 21 | 5.711 | 1.651 / 56.16 | element 8 |
| 16 | -8.556 | 0.8 | 1.883 / 40.76 | element 9 |
| 17 | 19.506 | 0.2 | air |  |
| 18 | 10.218 | 2.8 | 1.58313 / 59.38 | element 10, asphere |
| 19 | -47.461 | d19 | air | asphere |
| 20 | 50.425 | 1 | 1.6968 / 55.53 | element 11 |
| 21 | 10.296 | 2.136 | air |  |
| 22 | -43.475 | 1.2 | 1.53071 / 55.69 | element 12, asphere |
| 23 | -98.704 | d23 | air | asphere |
| 24 | -236.932 | 4.726 | 1.4971 / 81.56 | element 13, asphere |
| 25 | -18.026 | 14.729 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -3.5858E-05 | 2.4861E-07 | 4.94E-09 | -3.3927E-11 | 0 |
| 9 | 0 | -4.134E-05 | 2.559E-07 | 4.4168E-09 | -3.1422E-11 | 0 |
| 13 | 0 | -5.2983E-05 | 2.0253E-07 | -1.2792E-08 | 2.8958E-10 | -4.25E-12 |
| 14 | 0 | -6.2854E-05 | 8.4558E-07 | -1.8324E-08 | 2.5748E-10 | -3.5919E-12 |
| 18 | 0 | -2.1016E-04 | 2.4063E-06 | -4.7736E-08 | 2.1412E-10 | 0 |
| 19 | 0 | 1.3521E-04 | 2.7443E-06 | -4.1225E-08 | 4.3064E-10 | 0 |
| 22 | 0 | -9.6701E-05 | -6.1207E-06 | -1.9986E-08 | -8.1834E-10 | 0 |
| 23 | 0 | -9.4077E-05 | -5.7209E-06 | 2.0088E-08 | -6.4909E-10 | 0 |
| 24 | 0 | -8.6723E-05 | 3.9573E-07 | 1.7241E-10 | -4.8654E-12 | 0 |
| 25 | 0 | -6.4671E-05 | 2.1758E-07 | 1.5033E-09 | -7.8307E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.253 | mm | 0.049 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.729 | mm | 0.0589 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.25 deg, position 1 | 10.04 | mm | 0.201 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 34.01 | mm | 0.136 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.729 | mm | 0.0589 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 146.736 | mm | 0.587 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.729 | mm | 0.0734 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
