# Zoom lens, 6 elements, 4.6 to 17.76 mm, f/2.78 to 5.93

- lens: US8514497B2/example-5
- source: US8514497B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.6 to 17.76
- f_number: 2.78 to 5.93
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 6 elements and 2 aspheric surfaces. The focal length is 4.6 to 17.76 mm at f/2.78
to 5.93. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 4.6 | 2.78 | not given | 11.97 | 4.07 | 2.91 | 0.889877 |
| 2 | 11.12 | 4.33 | not given | 2.9 | 11.35 | 2.75 | 0.885175 |
| 3 | 17.76 | 5.93 | not given | 0.5 | 18.62 | 2.6 | 0.873097 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.908 | 1.05 | 1.98055 / 32.3 | element 1 |
| 2 | 5.296 | 1.49 | air | asphere |
| 3 | 8.103 | 1.47 | 2.1625 / 15.2 | element 2 |
| 4 | 13.535 | d4 | air |  |
| 5 | 4.081 | 1.99 | 1.864 / 40.6 | element 3, asphere |
| 6 | -387.078 | 0.5 | 1.84666 / 23.8 | element 4 |
| 7 | 3.363 | 0.63 | air |  |
| 8 | 9.034 | 0.94 | 1.7725 / 49.6 | element 5 |
| 9 | -22.918 | d9 | air |  |
| 10 | 22.853 | 1.5 | 1.64 / 60.1 | element 6 |
| 11 | -31.667 | d11 | air |  |
| 12 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.910365 | 4.34254E-04 | 8.20182E-08 | 2.62593E-07 | -5.29966E-09 |
| 5 | -0.805088 | 8.32607E-04 | 4.19416E-05 | -4.53459E-06 | 5.54859E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.89 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 11.12 | mm | 0.0445 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.89 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 17.76 | mm | 0.071 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.89 | mm | 0.00888 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_3`
  (calculated 0.873097). The patent means something else, or the number was misread.
