# Zoom lens, 11 elements, 5.21 to 14.99 mm, f/2.59 to 4.54

- lens: US7589910B2/embodiment-3
- source: US7589910B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.21 to 14.99
- f_number: 2.59 to 4.54
- half_field_deg: 43.25 to 17.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and personal digital
assistant". It has 11 elements and 4 aspheric surfaces. The focal length is 5.21 to 14.99 mm at
f/2.59 to 4.54, with a half field of 43.25 to 17.54 degrees. The table gives 3 positions.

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
| 1 | 5.21 | 2.59 | 43.25 | 20.728 | 3.666 | 3.876 | 0.599605 |
| 2 | 8.84 | 3.22 | not given | 7.873 | 7.944 | 4.489 | 0.600216 |
| 3 | 14.99 | 4.54 | 17.54 | 1.828 | 18.091 | 2.828 | 0.600123 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.836 | 1.6 | 1.7331 / 48.89 | element 1 |
| 2 | 9.152 | 3.92 | air | asphere |
| 3 | -291.648 | 0.9 | 1.7725 / 49.6 | element 2 |
| 4 | 11.095 | 3.78 | air |  |
| 5 | 19.286 | 3.48 | 1.801 / 34.97 | element 3 |
| 6 | -35.278 | 0.8 | 1.757 / 47.82 | element 4 |
| 7 | 200.518 | d7 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 8.011 | 1.66 | 1.79952 / 42.22 | element 5, asphere |
| 10 | 28.538 | 0.59 | air |  |
| 11 | 8.349 | 1.38 | 1.7725 / 49.6 | element 6 |
| 12 | 56.832 | 0.54 | 1.801 / 34.97 | element 7 |
| 13 | 4 | 2.03 | 1.48749 / 70.24 | element 8 |
| 14 | 5.976 | 0.44 | air |  |
| 15 | 12.402 | 0.5 | 1.68893 / 31.07 | element 9 |
| 16 | 6.376 | 1.85 | 1.43875 / 94.94 | element 10 |
| 17 | -48.301 | d17 | air | asphere |
| 18 | 12.225 | 2.77 | 1.43875 / 94.94 | element 11 |
| 19 | -120.579 | d19 | air | asphere |
| 20 | infinity | 1.24 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.39387E-04 | -7.80179E-07 | -6.87645E-09 | -1.52963E-10 | -3.38847E-12 | 2.20046E-14 | 8.85391E-16 |
| 9 | 0 | -1.06101E-04 | 2.72443E-07 | -1.08617E-07 | 2.33258E-09 | 0 | 0 | 0 |
| 17 | 0 | 1.38067E-04 | 2.21574E-05 | -4.54215E-06 | 2.25263E-07 | 0 | 0 | 0 |
| 19 | 0 | 7.83132E-05 | -7.56154E-06 | 1.72007E-07 | -1.73437E-09 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 2 | -1.29685E-17 |
| 9 | 0 |
| 17 | 0 |
| 19 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.21 | mm | 0.0208 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.25 deg, position 1 | 4.7 | mm | 0.094 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 8.84 | mm | 0.0354 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 14.99 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.54 deg, position 3 | 4.7 | mm | 0.094 | printed | TABLE-US-00005 or the text next to it |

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
