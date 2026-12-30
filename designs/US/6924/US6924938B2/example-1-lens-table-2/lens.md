# Zoom lens, 11 elements, 5.081 to 15.307 mm, f/2.87 to 3.53

- lens: US6924938B2/example-1-lens-table-2
- source: US6924938B2
- example: Example 1 lens table 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.081 to 15.307
- f_number: 2.87 to 3.53
- half_field_deg: 42.5 to 16.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and mobile information
terminal". It has 11 elements and 3 aspheric surfaces. The focal length is 5.081 to 15.307 mm at
f/2.87 to 3.53, with a half field of 42.5 to 16.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.081 | 2.87 | 42.5 | 1 | 18.345 | 1 | 1.056302 |
| 2 | 8.307 | not given | not given | 6.481 | 8.179 | 3.074 | 1.077445 |
| 3 | 15.307 | 3.53 | 16.9 | 15.868 | 0.847 | 5.883 | 1.111235 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.023 | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 22.712 | 1.757 | 1.497 / 81.6 | element 2 |
| 3 | 24.448 | 0.141 | air |  |
| 4 | 24.399 | 3.354 | 1.72916 / 54.7 | element 3 |
| 5 | 100.352 | d5 | air | asphere |
| 6 | 92.631 | 0.8 | 1.835 / 40.8 | element 4 |
| 7 | 6.089 | 4.846 | air |  |
| 8 | -13.244 | 0.8 | 1.5168 / 64.2 | element 5 |
| 9 | 9.018 | 3.524 | 1.702 / 33.3 | element 6 |
| 10 | -25.662 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 7.653 | 1.853 | 1.6968 / 55.5 | element 7, asphere |
| 13 | -78.558 | 2.72 | air |  |
| 14 | -49.283 | 0.8 | 1.834 / 43 | element 8 |
| 15 | 5.245 | 1.97 | 1.7725 / 55.5 | element 9 |
| 16 | -6.596 | 0.8 | 1.7552 / 33.3 | element 10 |
| 17 | 2508.659 | 6.154 | air |  |
| 18 | 33.022 | 1.4 | 1.64769 / 81.6 | element 11, asphere |
| 19 | -63.392 | d19 | air |  |
| 20 | infinity | 1.98 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 5.1558 | 1.09142E-04 | -7.88649E-07 | 6.95776E-09 | -2.88606E-11 |
| 12 | 0.5678 | -2.72169E-04 | -6.04473E-06 | 1.3819E-07 | -1.47112E-08 |
| 18 | -109722.6 | 7.20399E-04 | 1.32008E-05 | 7.50297E-07 | -2.83837E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.081 | mm | 0.0203 | printed | lens table of Example 1 lens table 2 in text.md |
| f_2 | focal length | position 2 | 8.307 | mm | 0.0332 | printed | lens table of Example 1 lens table 2 in text.md |
| f_3 | focal length | position 3 | 15.307 | mm | 0.0612 | printed | lens table of Example 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The lens is not sharp as printed: the rays from a far point spread by 0.05 mm on the axis at the
  wide end and by up to 0.4 mm at the edge at the long end, ten times more than in the other
  examples. The focal lengths and image distances are right, so a number of an asphere must be
  wrong. US 7,031,074 prints the same table. No single change makes it sharp.
