# Zoom lens, 9 elements, 18.2 to 52.1 mm, f/3.61 to 7

- lens: US9097880B2/example-6
- source: US9097880B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.2 to 52.1
- f_number: 3.61 to 7
- half_field_deg: 36.77 to 14.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 9 elements and 3 aspheric surfaces. The focal length is 18.2 to 52.1 mm at f/3.61
to 7, with a half field of 36.77 to 14.63 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d14 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.2 | 3.61 | 36.77 | 19.67 | 1.31 | 9.31 | 2.78 | 7.36 | 0.513227 |
| 2 | 35.33 | 5.31 | 21.05 | 5.92 | 0.64 | 6.78 | 3.81 | 19.22 | 0.522898 |
| 3 | 52.1 | 7 | 14.63 | 1.77 | -0.03 | 6.09 | 4.05 | 30.02 | 0.543629 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 285.744 | 0.7 | 1.834 / 37.2 | element 1 |
| 2 | 18.42 | 4.2 | air |  |
| 3 | -102.878 | 0.7 | 1.76802 / 49.2 | element 2 |
| 4 | 111.133 | 0.12 | air | asphere |
| 5 | 20.593 | 2.2 | 1.92286 / 20.9 | element 3 |
| 6 | 38.116 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 9.854 | 3.1 | 1.6935 / 53.2 | element 4, asphere |
| 9 | 40.931 | 0.46 | air |  |
| 10 | 16.372 | 3 | 1.55332 / 71.7 | element 5 |
| 11 | -18.056 | 0.7 | 1.78472 / 25.7 | element 6 |
| 12 | 49.252 | 0.58 | air |  |
| 13 | -45.968 | 0.9 | 1.76802 / 49.2 | element 7 |
| 14 | 145.258 | d14 | air | asphere |
| 15 | -542.068 | 1.5 | 1.84666 / 23.8 | element 8 |
| 16 | -37.397 | d16 | air |  |
| 17 | -12.055 | 0.9 | 1.804 / 46.6 | element 9 |
| 18 | -25.1 | d18 | air |  |
| 19 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 2.00154E-05 | -1.02309E-08 | 5.62424E-10 | -1.20907E-12 |
| 8 | 0 | 4.40958E-05 | 8.31775E-08 | 1.9521E-08 | 0 |
| 14 | 0 | 3.80991E-04 | 1.5393E-06 | 2.47609E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.2 | mm | 0.0728 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.77 deg, position 1 | 13.6 | mm | 0.272 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 35.33 | mm | 0.141 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.05 deg, position 2 | 13.6 | mm | 0.272 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 52.1 | mm | 0.208 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.63 deg, position 3 | 13.6 | mm | 0.272 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 11.8027): the printed height is that without distortion.
