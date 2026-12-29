# Zoom lens, 11 elements, 5.2 to 15 mm, f/2.66 to 4.67

- lens: US7589910B2/embodiment-1
- source: US7589910B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 15
- f_number: 2.66 to 4.67
- half_field_deg: 43.26 to 17.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and personal digital
assistant". It has 11 elements and 4 aspheric surfaces. The focal length is 5.2 to 15 mm at f/2.66
to 4.67, with a half field of 43.26 to 17.51 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 4.7.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 2.66 | 43.26 | 21.349 | 3.669 | 4.009 | 0.600023 |
| 2 | 8.83 | 3.29 | not given | 7.868 | 7.448 | 4.883 | 0.600235 |
| 3 | 15 | 4.67 | 17.51 | 1.825 | 17.837 | 2.771 | 0.600069 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.422 | 1.6 | 1.7331 / 48.89 | element 1 |
| 2 | 9.225 | 4.11 | air | asphere |
| 3 | -180.153 | 1.2 | 1.7725 / 49.6 | element 2 |
| 4 | 11.584 | 4.1 | air |  |
| 5 | 20.498 | 3.55 | 1.801 / 34.97 | element 3 |
| 6 | -34.36 | 1 | 1.757 / 47.82 | element 4 |
| 7 | 232.236 | d7 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 8.821 | 1.56 | 1.7725 / 49.6 | element 5, asphere |
| 10 | 22.899 | 0.1 | air |  |
| 11 | 7.072 | 1.45 | 1.8044 / 39.59 | element 6 |
| 12 | 11.355 | 0.7 | 1.801 / 34.97 | element 7 |
| 13 | 3.897 | 2.25 | 1.48749 / 70.24 | element 8 |
| 14 | 6.572 | 0.33 | air |  |
| 15 | 11.142 | 0.6 | 1.7495 / 35.28 | element 9 |
| 16 | 4.205 | 2.13 | 1.497 / 81.54 | element 10 |
| 17 | -100 | d17 | air | asphere |
| 18 | 12.952 | 2.5 | 1.43875 / 94.94 | element 11 |
| 19 | -153.191 | d19 | air | asphere |
| 20 | infinity | 1.24 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.28414E-04 | -6.57446E-07 | -6.30308E-09 | -1.72874E-10 | -2.57252E-12 | 2.1391E-14 | 7.39915E-16 |
| 9 | 0 | -7.05273E-05 | 5.04003E-07 | -6.78678E-08 | 1.47308E-09 | 0 | 0 | 0 |
| 17 | 0 | 4.43634E-05 | 1.20686E-05 | -4.69301E-06 | 1.28473E-07 | 0 | 0 | 0 |
| 19 | 0 | 6.54212E-05 | -8.10291E-06 | 1.9832E-09 | -2.19065E-09 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 2 | -1.13603E-17 |
| 9 | 0 |
| 17 | 0 |
| 19 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.26 deg, position 1 | 4.7 | mm | 0.094 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.83 | mm | 0.0353 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 15 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.51 deg, position 3 | 4.7 | mm | 0.094 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 4.7 mm at position 2: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
- **Doubtful value** `ih_3` (calculated 4.53173): the printed height is that without distortion.
- Field: the patent prints this height for every position.
- Aperture: the plots of the patent are labelled with these F-numbers.
