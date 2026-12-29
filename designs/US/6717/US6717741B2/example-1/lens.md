# Zoom lens, 6 elements, 38.9 to 90.501 mm, f/4.36 to 10.13

- lens: US6717741B2/example-1
- source: US6717741B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 90.501
- f_number: 4.36 to 10.13
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 6 elements and 8 aspheric
surfaces. The focal length is 38.9 to 90.501 mm at f/4.36 to 10.13. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 38.9 | 4.355 | not given | 10.3793 | 8.589153 |
| 2 | 55 | 6.158 | not given | 5.7048 | 21.386878 |
| 3 | 90.501 | 10.133 | not given | 1.2745 | 49.60467 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.4248 | 1.8 | 1.57099 / 50.8 | element 1, asphere |
| 2 | -44.8648 | 0.1 | air | asphere |
| 3 | 13.3993 | 4.1677 | 1.497 / 81.54 | element 2, asphere |
| 4 | -14.6629 | 0.1 | air |  |
| 5 | 150.2542 | 3 | 1.741 / 52.64 | element 3, asphere |
| 6 | 9.5818 | 1.5 | air |  |
| 7 | infinity | 1.4 | air | stop |
| 8 | 28.665 | 4 | 1.497 / 81.54 | element 4 |
| 9 | -19.3307 | d9 | air | asphere |
| 10 | -25.103 | 2.55 | 1.84666 / 23.78 | element 5, asphere |
| 11 | -16.178 | 3.5204 | air | asphere |
| 12 | -9.8112 | 1 | 1.804 / 46.57 | element 6, asphere |
| 13 | -59.2098 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 7.2295 | -1.8514E-04 | 1.5776E-07 | 4.7748E-08 | -6.964E-10 |
| 2 | 0 | -2.0493E-04 | 5.3847E-06 | -5.5169E-08 | 8.309E-11 |
| 3 | 0 | -1.6589E-04 | 5.3293E-06 | -1.2454E-07 | 8.1412E-10 |
| 5 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 9 | 0 | -1.0209E-04 | 3.928E-06 | -3.7759E-07 | 9.6845E-09 |
| 10 | -32.479 | -1.2968E-04 | 6.2041E-06 | -6.3178E-08 | 2.505E-10 |
| 11 | 0 | 1.121E-04 | 1.2916E-06 | 1.0579E-08 | -1.5846E-10 |
| 12 | 0 | 9.0402E-05 | 1.1654E-06 | -8.6752E-09 | 1.79E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.589 | mm | 0.0344 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.387 | mm | 0.0855 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 90.501 | mm | 0.362 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.607 | mm | 0.198 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
