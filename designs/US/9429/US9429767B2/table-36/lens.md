# Zoom lens, 8 elements, 3.88 to 14.94 mm, f/2.76 to 5.76

- lens: US9429767B2/table-36
- source: US9429767B2
- example: Table 36, TABLE-US-00036 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.88 to 14.94
- f_number: 2.76 to 5.76
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by HOYA CORPORATION from the patent "Imaging optical system". It has 8 elements and 8
aspheric surfaces. The focal length is 3.88 to 14.94 mm at f/2.76 to 5.76. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 3.88 | 2.76 | not given | 11.858 | 3.636 | 2 | 0.367339 |
| 2 | 6.6 | 3.65 | not given | 6.338 | 7.797 | 3.359 | 0.365844 |
| 3 | 14.94 | 5.76 | not given | 0.345 | 1.031 | 15.528 | 0.356994 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.842 | 0.5 | 1.61881 / 63.9 | element 1, asphere |
| 2 | 4.136 | 2.631 | air | asphere |
| 3 | infinity | 3.9 | 2.00069 / 25.5 |  |
| 4 | infinity | 0.549 | air |  |
| 5 | -8.811 | 0.5 | 1.7725 / 49.6 | element 2 |
| 6 | 62.28 | 0.1 | air |  |
| 7 | 20.044 | 1.06 | 1.84666 / 23.8 | element 3 |
| 8 | -33.695 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 4.222 | 1.93 | 1.4971 / 81.6 | element 4, asphere |
| 11 | -14.489 | 0.42 | air | asphere |
| 12 | 5.618 | 0.5 | 1.82115 / 24.1 | element 5, asphere |
| 13 | 3.53 | d13 | air | asphere |
| 14 | 7.192 | 1.23 | 1.437 / 95.1 | element 6 |
| 15 | 176.896 | 0.1 | air |  |
| 16 | 5.558 | 0.51 | 1.72342 / 38 | element 7 |
| 17 | 4.574 | d17 | air |  |
| 18 | -6.184 | 0.87 | 1.54358 / 55.7 | element 8 |
| 19 | -5.546 | 0.9 | air | asphere |
| 20 | infinity | 4.6 | 1.7725 / 49.6 | asphere |
| 21 | infinity | 0.1 | air |  |
| 22 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -6.91367E-04 | 4.04577E-05 | -3.13163E-07 |
| 2 | 0 | -1.25896E-03 | -1.21355E-05 | 1.4319E-06 |
| 10 | 0 | -9.52037E-04 | 5.09093E-05 | -2.91076E-06 |
| 11 | 0 | 2.49985E-03 | -1.36991E-04 | 3.13634E-06 |
| 12 | 0 | 1.64156E-03 | -2.49061E-04 | -2.09117E-05 |
| 13 | 0 | 1.02248E-03 | -1.17418E-04 | -3.78969E-05 |
| 19 | 0 | 8.11685E-04 | -5.17714E-04 | 1.71643E-05 |
| 20 | 0 | 7.52873E-04 | -3.99873E-04 | 1.27203E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.88 | mm | 0.0155 | printed | TABLE-US-00036 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.37 | mm | 0.006 | printed | TABLE-US-00036 or the text next to it |
| f_2 | focal length | position 2 | 6.6 | mm | 0.051 | printed | TABLE-US-00036 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37 | mm | 0.006 | printed | TABLE-US-00036 or the text next to it |
| f_3 | focal length | position 3 | 14.94 | mm | 0.0598 | printed | TABLE-US-00036 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37 | mm | 0.00747 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_3`
  (calculated 0.356994). The patent means something else, or the number was misread.
