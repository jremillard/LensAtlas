# Zoom lens, 6 elements, 28.5 to 102.4 mm, f/4.1 to 8.7

- lens: US5455714A/embodiment-1
- source: US5455714A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.5 to 102.4
- f_number: 4.1 to 8.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co. Ltd. from the patent "Zoom lens system". It has 6 elements and 6 aspheric
surfaces. The focal length is 28.5 to 102.4 mm at f/4.1 to 8.7. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 28.5 | 4.1 | not given | 14.5 | 15.149 | 7.900714 |
| 2 | 54 | 6.5 | not given | 6.5 | 7.388 | 32.257967 |
| 3 | 102.4 | 8.7 | not given | 2 | 2.2 | 77.743288 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -621.118 | 1.4 | 1.7545 / 51.57 | element 1, asphere |
| 2 | 29.169 | 1 | air | asphere |
| 3 | 24.63 | 2.2 | 1.84666 / 23.82 | element 2 |
| 4 | 33.016 | d4 | air |  |
| 5 | 16.674 | 1.8 | 1.8335 / 21 | element 3 |
| 6 | 12.065 | 1 | air |  |
| 7 | 13.884 | 4.7 | 1.5817 / 69.75 | element 4, asphere |
| 8 | -23.266 | 1 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -28.494 | 2.8 | 1.84666 / 23.82 | element 5, asphere |
| 11 | -21.086 | 3.3 | air | asphere |
| 12 | -15.361 | 1.1 | 1.67 / 57.07 | element 6 |
| 13 | 1528.748 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -2.8924E-04 | 3.5957E-06 | -2.1747E-08 | 7.1141E-11 | -9.7643E-14 |
| 2 | 0 | -2.9376E-04 | 4.1997E-06 | -2.6991E-08 | 1.0207E-10 | -1.2441E-13 |
| 7 | 0 | -2.5981E-05 | -2.923E-07 | 1.5188E-08 | -5.3736E-12 | -1.7459E-12 |
| 8 | 0 | 1.6286E-05 | -6.0871E-07 | 2.296E-08 | -2.6662E-11 | -2.9724E-12 |
| 10 | 0 | 1.1827E-04 | -5.9324E-08 | 5.5447E-08 | -6.5625E-10 | 1.8762E-12 |
| 11 | 0 | 1.0287E-04 | 5.9974E-07 | 8.2675E-09 | 4.3851E-10 | -4.3672E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.5 | mm | 0.114 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 54 | mm | 0.216 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 102.4 | mm | 0.41 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
