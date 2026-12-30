# Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.6 to 7.9

- lens: US5327290A/example-1
- source: US5327290A
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 86.6
- f_number: 3.6 to 7.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 5 elements and 3 aspheric surfaces. The focal length is 39.3 to 86.6 mm at f/3.6 to 7.9. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | not given | 10.059 | 9.737086 |
| 2 | 58.5 | 5.3 | not given | 5.248 | 25.725358 |
| 3 | 86.6 | 7.9 | not given | 2.04 | 49.193906 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.135 | 1.8 | 1.5168 / 64.2 | element 1 |
| 2 | 3077.775 | 0.82 | air |  |
| 3 | -18.9 | 1 | 1.77551 / 37.9 | element 2 |
| 4 | -103.884 | 4.675 | air |  |
| 5 | 31.224 | 3.5 | 1.5168 / 64.2 | element 3 |
| 6 | -15.969 | 2 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | -35.898 | 4 | 1.7552 / 27.51 | element 4, asphere |
| 9 | -29.512 | 6 | air |  |
| 10 | -10.788 | 1.044 | 1.7495 / 50 | element 5, asphere |
| 11 | -41.278 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -1 | 2.8799E-05 | 1.054E-07 | -7.4715E-10 | -1.2474E-11 | 2.2951E-13 |
| 8 | 0 | 4.3638E-05 | 1.3233E-07 | 1.7788E-10 | -3.9761E-11 | 3.8362E-13 |
| 10 | 0 | 2.9123E-06 | 9.8436E-08 | -4.5252E-09 | 7.8497E-11 | 1.2647E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 58.5 | mm | 0.234 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 86.6 | mm | 0.346 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
