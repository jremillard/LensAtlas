# Zoom lens, 11 elements, 5.2 to 14.99 mm, f/2.64 to 4.59

- lens: US7589910B2/embodiment-2
- source: US7589910B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 14.99
- f_number: 2.64 to 4.59
- half_field_deg: 43.27 to 17.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and personal digital
assistant". It has 11 elements and 4 aspheric surfaces. The focal length is 5.2 to 14.99 mm at
f/2.64 to 4.59, with a half field of 43.27 to 17.51 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 4.7.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 2.64 | 43.27 | 21.394 | 3.67 | 3.942 | 0.600188 |
| 2 | 8.83 | 3.26 | not given | 7.964 | 7.459 | 4.803 | 0.600464 |
| 3 | 14.99 | 4.59 | 17.51 | 1.817 | 17.706 | 2.819 | 0.599577 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.933 | 1.6 | 1.7331 / 48.89 | element 1 |
| 2 | 9.257 | 4.18 | air | asphere |
| 3 | -120.099 | 1.2 | 1.7725 / 49.6 | element 2 |
| 4 | 11.127 | 3.62 | air |  |
| 5 | 19.306 | 3.69 | 1.801 / 34.97 | element 3 |
| 6 | -32.934 | 1 | 1.757 / 47.82 | element 4 |
| 7 | 336.795 | d7 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 7.961 | 1.68 | 1.7725 / 49.6 | element 5, asphere |
| 10 | 27.338 | 0.65 | air |  |
| 11 | 8.555 | 1.36 | 1.7432 / 49.34 | element 6 |
| 12 | 15.735 | 0.7 | 1.801 / 34.97 | element 7 |
| 13 | 4 | 2.19 | 1.48749 / 70.24 | element 8 |
| 14 | 6.098 | 0.35 | air |  |
| 15 | 10.495 | 0.61 | 1.69895 / 30.13 | element 9 |
| 16 | 6.28 | 1.84 | 1.43875 / 94.94 | element 10 |
| 17 | -75.82 | d17 | air | asphere |
| 18 | 12.809 | 2.5 | 1.43875 / 94.94 | element 11 |
| 19 | -282.974 | d19 | air | asphere |
| 20 | infinity | 1.24 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.32978E-04 | -7.12156E-07 | -5.44124E-09 | -1.64121E-10 | -3.45408E-12 | 2.29505E-14 | 9.05635E-16 |
| 9 | 0 | -1.04029E-04 | -2.77447E-07 | -6.56948E-08 | 1.04196E-09 | 0 | 0 | 0 |
| 17 | 0 | 1.48398E-04 | 1.72916E-05 | -3.99171E-06 | 1.80296E-07 | 0 | 0 | 0 |
| 19 | 0 | 7.02797E-05 | -7.99511E-06 | 1.94122E-07 | -2.22699E-09 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 2 | -1.23794E-17 |
| 9 | 0 |
| 17 | 0 |
| 19 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.27 deg, position 1 | 4.7 | mm | 0.094 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 8.83 | mm | 0.0353 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 14.99 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.51 deg, position 3 | 4.7 | mm | 0.094 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, conic constants, aspheric terms.
- The ninth surface's A4 is printed as +1.04029E-4; it is read as -1.04029E-4, without which the
  axis spot is some hundred times larger.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with these F-numbers.
