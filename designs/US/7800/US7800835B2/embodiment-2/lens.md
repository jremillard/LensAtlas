# Zoom lens, 9 elements, 18.5 to 53.5 mm, f/3.59 to 5.77

- lens: US7800835B2/embodiment-2
- source: US7800835B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.5
- f_number: 3.59 to 5.77
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup device". It has 9
elements and 3 aspheric surfaces. The focal length is 18.5 to 53.5 mm at f/3.59 to 5.77. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 |
|---|---|---|---|---|---|
| 1 | 18.5 | 3.59 | not given | 43.1912 | 38.734855 |
| 2 | 31.52 | 4.56 | not given | 18.6359 | 52.939131 |
| 3 | 53.5 | 5.77 | not given | 4.2964 | 76.931439 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.9357 | 1.7 | 1.7725 / 49.6 | element 1 |
| 2 | 18.0216 | 0.7235 | air |  |
| 3 | 17.7152 | 2.2 | 1.529962 / 55.8 | element 2, asphere |
| 4 | 11.9093 | 9.9873 | air | asphere |
| 5 | 23.4743 | 3.3666 | 1.846663 / 23.7 | element 3 |
| 6 | 32.5433 | d6 | air |  |
| 7 | 18.1222 | 4.5367 | 1.51742 / 52.1 | element 4 |
| 8 | -367.1211 | 2 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 21.612 | 3.7954 | 1.496997 / 81.6 | element 5 |
| 11 | -32.4448 | 1 | 1.834001 / 37.3 | element 6 |
| 12 | 25.9333 | 1.9302 | air |  |
| 13 | -237.9522 | 1.4617 | 1.529962 / 55.8 | element 7 |
| 14 | -46.2113 | 2.6984 | air | asphere |
| 15 | -21.7033 | 1 | 1.806099 / 33.2 | element 8 |
| 16 | -28.7809 | 2.2292 | 1.487489 / 70.4 | element 9 |
| 17 | -14.5574 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.7778E-05 | -3.7902E-07 | 1.5664E-09 | -2.7367E-12 |
| 4 | -0.6179 | 3.3097E-05 | -5.7868E-07 | 2.5885E-09 | -5.1844E-12 |
| 14 | 0 | 7.0259E-05 | 2.6014E-07 | -1.8124E-10 | 1.4396E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 31.52 | mm | 0.126 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 53.5 | mm | 0.214 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
