# Zoom lens, 12 elements, 5.8 to 23.2 mm, f/2.77 to 4.17

- lens: US7164541B2/example-2-2
- source: US7164541B2
- example: Example 2-2, TABLE-US-00031 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 23.2
- f_number: 2.77 to 4.17
- half_field_deg: 40.08 to 11.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and mobile information
terminal". It has 12 elements and 3 aspheric surfaces. The focal length is 5.8 to 23.2 mm at f/2.77
to 4.17, with a half field of 40.08 to 11.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.8 | 2.77 | 40.08 | 1.2 | 18.5 | 7.91 | 2 | 0.990197 |
| 2 | 14.5 | 3.43 | not given | 14.43 | 5.27 | 4.12 | 5.8 | 0.987069 |
| 3 | 23.2 | 4.17 | 11.02 | 18.7 | 1 | 1 | 8.92 | 0.981007 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 47.947 | 4 | 1.7725 / 49.62 | element 2 |
| 3 | 777.812 | 0.1 | air |  |
| 4 | 34 | 3.26 | 1.62041 / 60.34 | element 3 |
| 5 | 174.44 | d5 | air |  |
| 6 | -189.66 | 1 | 1.8061 / 40.73 | element 4, asphere |
| 7 | 8.326 | 5.48 | air |  |
| 8 | -12.745 | 1 | 1.48749 / 70.44 | element 5 |
| 9 | 16.747 | 3.56 | 1.7495 / 35.04 | element 6 |
| 10 | -25.024 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 10.726 | 3.43 | 1.744 / 44.9 | element 7, asphere |
| 13 | -64.74 | 0.46 | air |  |
| 14 | 22.316 | 0.8 | 1.69895 / 30.05 | element 8 |
| 15 | 7.8 | 4.5 | 1.48749 / 70.44 | element 9 |
| 16 | -99.262 | 0.8 | 1.7552 / 27.53 | element 10 |
| 17 | 8.337 | 0.68 | air |  |
| 18 | 18.012 | 2.3 | 1.62041 / 60.34 | element 11 |
| 19 | -28.24 | d19 | air |  |
| 20 | 10.975 | 2.2 | 1.48749 / 70.44 | element 12, asphere |
| 21 | 30 | 3.16 | air |  |
| 22 | infinity | 3.26 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.57026E-05 | -5.9187E-07 | 4.32704E-09 | -1.7804E-11 |
| 12 | 0 | -1.14646E-04 | -1.28319E-07 | -9.13454E-09 | 5.08427E-11 |
| 20 | 0 | -6.3862E-05 | 3.96426E-06 | -1.65462E-07 | 3.08386E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | TABLE-US-00031 or the text next to it |
| f_2 | focal length | position 2 | 14.5 | mm | 0.058 | printed | TABLE-US-00031 or the text next to it |
| f_3 | focal length | position 3 | 23.2 | mm | 0.0928 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Aperture: the plots of the patent are labelled with these F-numbers.
