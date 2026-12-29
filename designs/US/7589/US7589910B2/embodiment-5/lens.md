# Zoom lens, 9 elements, 5.24 to 13.1 mm, f/2.9 to 4.2

- lens: US7589910B2/embodiment-5
- source: US7589910B2
- example: Embodiment 5, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.24 to 13.1
- f_number: 2.9 to 4.2
- half_field_deg: 43.05 to 19.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and personal digital
assistant". It has 9 elements and 4 aspheric surfaces. The focal length is 5.24 to 13.1 mm at f/2.9
to 4.2, with a half field of 43.05 to 19.72 degrees. The table gives 3 positions.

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
- Field: image heights up to 4.7.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 5.24 | 2.9 | 43.05 | 22.434 | 6.76 | 0.599981 |
| 2 | 8.13 | 3.35 | not given | 10.222 | 9.309 | 0.599982 |
| 3 | 13.1 | 4.2 | 19.72 | 1.816 | 13.696 | 0.599725 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.994 | 1.6 | 1.7331 / 48.89 | element 1 |
| 2 | 9.233 | 3.01 | air | asphere |
| 3 | 54.196 | 0.9 | 1.7725 / 49.6 | element 2 |
| 4 | 8.75 | 3.6 | air |  |
| 5 | 16.669 | 2.89 | 1.71736 / 29.52 | element 3 |
| 6 | 250 | d6 | air | asphere |
| 7 | infinity | 1 | air | stop |
| 8 | 8.038 | 1.57 | 1.79952 / 42.22 | element 4, asphere |
| 9 | 35.515 | 0.1 | air |  |
| 10 | 10.515 | 1.56 | 1.7725 / 49.6 | element 5 |
| 11 | -13.804 | 0.96 | 1.834 / 37.16 | element 6 |
| 12 | 4.277 | 3.53 | 1.497 / 81.54 | element 7 |
| 13 | 8 | 0.25 | air |  |
| 14 | 7.23 | 0.5 | 1.734 / 51.47 | element 8 |
| 15 | 4.239 | 3.4 | 1.43875 / 94.94 | element 9 |
| 16 | -19.927 | d16 | air | asphere |
| 17 | infinity | 1.24 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.05887E-04 | -2.3493E-06 | 8.58632E-09 | -8.29139E-11 | -4.17598E-12 | 1.45126E-14 | 9.40862E-16 |
| 6 | 0 | -2.66404E-05 | 2.51497E-07 | -1.81549E-08 | 9.02091E-11 | 0 | 0 | 0 |
| 8 | 0 | -8.70033E-05 | 4.18211E-07 | -1.17839E-07 | 4.35044E-09 | 0 | 0 | 0 |
| 16 | 0 | 2.47518E-04 | 4.61017E-06 | -2.17379E-06 | 1.54197E-08 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 2 | -1.2338E-17 |
| 6 | 0 |
| 8 | 0 |
| 16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.24 | mm | 0.021 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.05 deg, position 1 | 4.7 | mm | 0.094 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 8.13 | mm | 0.0325 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 13.1 | mm | 0.0524 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 19.72 deg, position 3 | 4.7 | mm | 0.094 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Image height 4.7 mm at position 2: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
- Field: the patent prints this height for every position.
- Aperture: the plots of the patent are labelled with these F-numbers.
