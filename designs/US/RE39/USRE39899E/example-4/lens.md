# Zoom lens, 8 elements, 3.144 to 9.07 mm, f/2.78 to 4.35

- lens: USRE39899E/example-4
- source: USRE39899E
- example: Example 4, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.144 to 9.07
- f_number: 2.78 to 4.35
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 8 elements and 2
aspheric surfaces. The focal length is 3.144 to 9.07 mm at f/2.78 to 4.35. The table gives 3
positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.144 | 2.78 | not given | 0.56 | 4.78 | 3.73 | 1.29 | 2.838604 |
| 2 | 5.518 | 3.34 | not given | 3.27 | 2.27 | 2.4 | 2.16 | 3.284047 |
| 3 | 9.07 | 4.35 | not given | 4.59 | 0.74 | 0.53 | 2.95 | 4.393608 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.466 | 2.06 | 1.48749 / 70.23 | element 1 |
| 2 | 325.991 | d2 | air |  |
| 3 | 19.366 | 0.48 | 1.84666 / 23.78 | element 2 |
| 4 | 3.135 | 1.51 | air |  |
| 5 | -7.92 | 0.46 | 1.48749 / 70.23 | element 3 |
| 6 | 4.42 | 1.49 | 1.84666 / 23.78 | element 4 |
| 7 | 241.864 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 4.925 | 1.91 | 1.56384 / 60.67 | element 5, asphere |
| 10 | -9.657 | 0.07 | air |  |
| 11 | 4.433 | 1.64 | 1.7725 / 49.6 | element 6 |
| 12 | 147.741 | 0.4 | 1.84666 / 23.78 | element 7 |
| 13 | 2.588 | d13 | air |  |
| 14 | 5.552 | 1.4 | 1.56384 / 60.67 | element 8, asphere |
| 15 | -26.965 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.218 | -1.70776E-03 | 3.80242E-06 | 6.65158E-07 | -2.95559E-08 |
| 14 | 0 | -5.91729E-04 | -4.46239E-05 | 1.89881E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.144 | mm | 0.0126 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 5.518 | mm | 0.0221 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 9.07 | mm | 0.0363 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 2 mm at position 1: no field angle is given for it.
- Image height 2 mm at position 2: no field angle is given for it.
- Image height 2 mm at position 3: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
