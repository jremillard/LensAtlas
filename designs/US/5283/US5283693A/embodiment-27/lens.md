# Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.6

- lens: US5283693A/embodiment-27
- source: US5283693A
- example: Embodiment 27, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.6 to 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 5
elements and 7 aspheric surfaces. The focal length is 36 to 68 mm at f/4.6 to 5.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.6 | not given | 17.965 | 8.55 | 35.229625 |
| 2 | 49.5 | 5.2 | not given | 8.433 | 17.887 | 35.231434 |
| 3 | 68 | 5.6 | not given | 1.5 | 30.715 | 35.234339 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -170.416 | 1.512 | 1.765 / 46.25 | element 1, asphere |
| 2 | 21.21 | 4.516 | air |  |
| 3 | 37.799 | 3.709 | 1.7552 / 27.51 | element 2, asphere |
| 4 | 102.293 | d4 | air | asphere |
| 5 | infinity | 3 | air | stop |
| 6 | 14.331 | 6.173 | 1.5817 / 69.75 | element 3, asphere |
| 7 | -150.628 | 4.545 | air |  |
| 8 | -60.123 | 2.428 | 1.84666 / 23.82 | element 4, asphere |
| 9 | 537.386 | d9 | air | asphere |
| 10 | 26.725 | 2 | 1.7552 / 27.51 | element 5, asphere |
| 11 | 22.657 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.1315E-05 | -2.0835E-07 | 2.0182E-09 | -9.1446E-12 | 2.2452E-14 |
| 3 | 0 | -9.4258E-05 | 5.095E-08 | -3.4422E-09 | -1.2714E-11 | 1.2617E-14 |
| 4 | 0 | -8.1985E-05 | 1.9722E-07 | -7.6604E-09 | 5.7145E-11 | -2.2418E-13 |
| 6 | 0 | -8.4015E-06 | -5.3066E-08 | 6.6358E-10 | -7.9093E-12 | 3.8347E-14 |
| 8 | 0 | 6.7423E-05 | 1.6107E-07 | -6.2744E-09 | 4.6187E-13 | -8.2214E-14 |
| 9 | 0 | 1.4236E-04 | 3.6046E-07 | 2.1154E-09 | -1.7834E-11 | -4.1541E-13 |
| 10 | 0 | -3.2308E-06 | 8.1768E-08 | -7.1421E-10 | 2.75E-12 | -1.3482E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 27 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 27 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 27 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
