# Zoom lens, 4 elements, 36.2 to 77.5 mm, f/3.6 to 7.8

- lens: US5327290A/example-7
- source: US5327290A
- example: Example 7, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 77.5
- f_number: 3.6 to 7.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 4 elements and 4 aspheric surfaces. The focal length is 36.2 to 77.5 mm at f/3.6 to 7.8. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 36.2 | 3.6 | not given | 11.268 | 9.709358 |
| 2 | 53 | 5.3 | not given | 6.856 | 24.150374 |
| 3 | 77.5 | 7.8 | not given | 3.85 | 45.21755 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.987 | 2.3 | 1.75 / 25.14 | element 1, asphere |
| 2 | 30.826 | 5.06 | air | asphere |
| 3 | 71.908 | 4.13 | 1.51728 / 69.68 | element 2 |
| 4 | -11.808 | d4 | air | asphere |
| 5 | -46.863 | 3.68 | 1.5834 / 30.23 | element 3, asphere |
| 6 | -31.583 | 5.52 | air |  |
| 7 | -10.733 | 1 | 1.7495 / 50 | element 4 |
| 8 | -52.397 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.00026 | -1.1458E-04 | 5.5351E-07 | -3.6548E-08 | -2.0836E-08 | -2.595E-09 | -2.6722E-11 | -2.2478E-12 |
| 2 | -0.00467 | -3.8673E-06 | 7.7894E-07 | 4.4881E-07 | 5.6878E-08 | 5.2402E-09 | 2.4177E-11 | 1.5321E-12 |
| 4 | 0.046 | 2.3043E-05 | -4.854E-07 | -1.0846E-08 | 3.3309E-09 | 5.9141E-10 | -5.333E-11 | -4.8335E-12 |
| 5 | -0.00034 | 6.6243E-05 | -2.4166E-06 | 6.0706E-08 | 3.3708E-08 | 2.5499E-09 | 4.6857E-11 | -2.0217E-11 |

| surface | A11 | A12 |
|---|---|---|
| 1 | 8.7106E-14 | 7.0965E-15 |
| 2 | -2.066E-14 | -7.2519E-16 |
| 4 | -6.3408E-14 | -6.2213E-16 |
| 5 | 1.0135E-13 | -5.3134E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 53 | mm | 0.212 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 77.5 | mm | 0.31 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
