# Zoom lens, 7 elements, 26.25 to 8.75 mm, f/6.16

- lens: US7903343B2/example-4
- source: US7903343B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, conic
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 26.25 to 8.75
- f_number: 6.16
- half_field_deg: 22 to 33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom eyepiece lens system". It has 7 elements with
spherical surfaces only. The focal length is 26.25 to 8.75 mm at f/6.16, with a half field of 22 to
33 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d1 | d4 | d9 | d10 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 26.25 | 6.16 | 22 | 21.8 | 26.66 | 8.05 | 3.75 | -5.922816 |
| 2 | 8.75 | 6.16 | 33 | 16.6 | 0.7 | 13.32 | 36.81 | -18.289283 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | stop in the patent, stop |
| 2 | 298.473 | 1.3 | 1.80518 / 25.3 | 1 in the patent, element 1 |
| 3 | 36 | 6.4 | 1.6223 / 53.1 | 2 in the patent, element 2 |
| 4 | -30.5 | d4 | air | 3 in the patent |
| 5 | 48.566 | 1.7 | 1.80518 / 25.3 | 4 in the patent, element 3 |
| 6 | 25 | 9.8 | 1.62041 / 60.1 | 5 in the patent, element 4 |
| 7 | -80 | 0.3 | air | 6 in the patent |
| 8 | 50 | 4.7 | 1.6935 / 53.4 | 7 in the patent, element 5, conic |
| 9 | -91.1 | d9 | air | 8 in the patent, conic |
| 10 | infinity | d10 | air | 9 in the patent |
| 11 | -31.44 | 3.9 | 1.80384 / 33.9 | 10 in the patent, element 6 |
| 12 | -16 | 1.2 | 1.62041 / 60.1 | 11 in the patent, element 7 |
| 13 | 31.44 | d13 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 8 | -7 |
| 9 | -7 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26.25 | mm | 0.105 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | -5.92 | mm | 0.0237 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 22 deg, position 1 | 10.6 | mm | 0.212 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 8.75 | mm | 0.035 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | -18.29 | mm | 0.0732 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 33 deg, position 2 | 5.7 | mm | 0.114 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, number of surfaces.
- Eyepiece traced from the eye side: the aperture stop is the eyepoint, at the eye relief in front
  of the first lens surface. The plane between the second and third groups is the field stop.
- **Doubtful value** `ih_2` (calculated 5.35246): printed IH 5.7 is about f tan(w); the traced real
  chief ray gives about 5.3 because of the eyepiece's distortion.
