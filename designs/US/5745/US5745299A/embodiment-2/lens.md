# Zoom lens, 9 elements, 39.1 to 126.2 mm, f/4.8 to 10.6

- lens: US5745299A/embodiment-2
- source: US5745299A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 126.2
- f_number: 4.8 to 10.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 39.1 to 126.2 mm at f/4.8 to 10.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d6 | d11 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 39.1 | 4.8 | not given | 2.1422 | 3.1245 | 13.9984 | 8.812641 |
| 2 | 70.3 | not given | not given | 13.401 | 3.324 | 6.21 | 32.076201 |
| 3 | 126.2 | 10.6 | not given | 22.85 | 3.724 | 1.322 | 71.369433 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.891 | 3.7 | 1.84666 / 23.78 | element 1 |
| 2 | 15.8531 | 0.23 | air |  |
| 3 | 12.934 | 0.43 | 1.52725 / 42.32 | element 2, asphere |
| 4 | 14.2983 | 2.76 | 1.54814 / 45.82 | element 3 |
| 5 | 23.455 | d5 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -9.23 | 1.4 | 1.7995 / 42.34 | element 4 |
| 8 | -13.4092 | 0.1 | air |  |
| 9 | 45.46 | 4.63 | 1.48749 / 70.44 | element 5 |
| 10 | -9.7289 | 0.2 | 1.52725 / 42.32 | element 6 |
| 11 | -11.224 | d11 | air | asphere |
| 12 | -59.749 | 3.71 | 1.68893 / 31.16 | element 7 |
| 13 | -21.199 | 0.2 | 1.52725 / 42.32 | element 8 |
| 14 | -33.677 | 2.43 | air | asphere |
| 15 | -13.8729 | 1.6 | 1.6968 / 55.46 | element 9 |
| 16 | 480.505 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.2259 | 2.969E-06 | -1.1515E-07 | 2.2574E-09 | -1.5781E-11 |
| 11 | -0.44556 | 4.7693E-05 | 3.4569E-07 | -1.5102E-08 | 2.3029E-10 |
| 14 | 6.1858 | -5.4976E-05 | 2.3559E-07 | -2.2466E-09 | 8.1111E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 70.3 | mm | 0.281 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 126.2 | mm | 0.505 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: the text prints the exponents without their minus sign, and the first one of surface 14
  as "51"; read as 10^-5.
