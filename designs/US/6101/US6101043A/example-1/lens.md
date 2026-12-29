# Zoom lens, 11 elements, 5.1 to 29.5 mm, f/2.47 to 3.5

- lens: US6101043A/example-1
- source: US6101043A
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 29.5
- f_number: 2.47 to 3.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 11 elements and 6
aspheric surfaces. The focal length is 5.1 to 29.5 mm at f/2.47 to 3.5. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.47 | not given | 0.5 | 10.54 | 5.02 | 1 | 4.197614 |
| 2 | 12 | 2.88 | not given | 6.229 | 4.811 | 2.671 | 3.349 | 4.189653 |
| 3 | 29.5 | 3.5 | not given | 10.54 | 0.5 | 0.2 | 5.82 | 4.200753 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.996 | 0.8 | 1.8335 / 21 | element 1 |
| 2 | 21.914 | 3.302 | 1.60311 / 60.74 | element 2 |
| 3 | -73.535 | 0.1 | air |  |
| 4 | 13.657 | 1.66 | 1.713 / 53.93 | element 3 |
| 5 | 22.983 | d5 | air |  |
| 6 | 23.565 | 0.65 | 1.7725 / 49.77 | element 4 |
| 7 | 5.746 | 3.043 | air |  |
| 8 | -7.343 | 0.7 | 1.7725 / 49.77 | element 5, asphere |
| 9 | 8.3 | 1.434 | 1.84666 / 23.82 | element 6 |
| 10 | -31.736 | d10 | air | asphere |
| 11 | infinity | 0.5 | air | stop |
| 12 | 10.624 | 1.643 | 1.6968 / 56.47 | element 7, asphere |
| 13 | -28.755 | 0.6 | 1.84666 / 23.82 | element 8 |
| 14 | 45.584 | d14 | air | asphere |
| 15 | 6.982 | 2.727 | 1.68828 / 52.89 | element 9 |
| 16 | 118.458 | 0.1 | air |  |
| 17 | 10.853 | 1.772 | 1.48749 / 70.44 | element 10 |
| 18 | -61.268 | 0.1 | air |  |
| 19 | -611.273 | 1 | 1.84666 / 23.82 | element 11, asphere |
| 20 | 10.062 | d20 | air | asphere |
| 21 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 5.8736E-04 | -3.7613E-05 | 1.5455E-06 | 0 |
| 10 | 0 | 2.7038E-04 | -1.2672E-05 | -5.2313E-07 | 8.3144E-08 |
| 12 | 0 | -1.0024E-04 | 2.2829E-05 | -3.8887E-06 | 2.4924E-07 |
| 14 | 0 | 7.9577E-05 | 8.3193E-06 | -1.2804E-06 | 8.9044E-08 |
| 19 | 0 | 1.0674E-03 | -8.3586E-05 | 1.12E-06 | 0 |
| 20 | 0 | 2.9367E-03 | -3.2238E-05 | 2.4911E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 29.5 | mm | 0.118 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
