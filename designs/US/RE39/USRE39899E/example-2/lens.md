# Zoom lens, 9 elements, 2.924 to 8.425 mm, f/2.78 to 4.22

- lens: USRE39899E/example-2
- source: USRE39899E
- example: Example 2, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.924 to 8.425
- f_number: 2.78 to 4.22
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 9 elements and one
aspheric surface. The focal length is 2.924 to 8.425 mm at f/2.78 to 4.22. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.924 | 2.78 | not given | 0.36 | 4.46 | 2.85 | 1.02 | 2.688644 |
| 2 | 5.049 | 3.39 | not given | 2.53 | 2.29 | 1.7 | 1.85 | 3.003357 |
| 3 | 8.425 | 4.22 | not given | 4.14 | 0.69 | 0.5 | 1.88 | 4.179174 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.603 | 0.64 | 1.84666 / 23.78 | element 1 |
| 2 | 6.804 | 2.74 | 1.60311 / 60.64 | element 2 |
| 3 | 121.247 | d3 | air |  |
| 4 | 21.867 | 0.41 | 1.6516 / 58.55 | element 3 |
| 5 | 2.74 | 1.87 | air |  |
| 6 | -17.627 | 0.37 | 1.56384 / 60.67 | element 4 |
| 7 | 10.992 | -0.01 | air |  |
| 8 | 4.352 | 0.93 | 1.80518 / 25.42 | element 5 |
| 9 | 6.985 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 6.533 | 1.96 | 1.6779 / 55.34 | element 6, asphere |
| 12 | -6.275 | 0.45 | air |  |
| 13 | 6.079 | 1.25 | 1.60311 / 60.64 | element 7 |
| 14 | -9.868 | 0.07 | air |  |
| 15 | 25.676 | 0.37 | 1.84666 / 23.78 | element 8 |
| 16 | 2.938 | d16 | air |  |
| 17 | 7.544 | 0.91 | 1.58913 / 61.14 | element 9 |
| 18 | -46.01 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.218 | -4.7909E-03 | 7.18792E-04 | -2.84416E-04 | 4.21243E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.924 | mm | 0.0117 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 5.049 | mm | 0.0202 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 8.425 | mm | 0.0337 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 1.8 mm at position 1: no field angle is given for it.
- Image height 1.8 mm at position 2: no field angle is given for it.
- Image height 1.8 mm at position 3: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
