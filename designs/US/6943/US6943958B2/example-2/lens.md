# Zoom lens, 12 elements, 11.28 to 21.58 mm, f/2.85 to 3.48

- lens: US6943958B2/example-2
- source: US6943958B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.28 to 21.58
- f_number: 2.85 to 3.48
- half_field_deg: 46.9 to 28.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens system and camera using the same". It
has 12 elements and 3 aspheric surfaces. The focal length is 11.28 to 21.58 mm at f/2.85 to 3.48,
with a half field of 46.9 to 28.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d23 | d26 |
|---|---|---|---|---|---|---|
| 1 | 11.28 | 2.85 | 46.9 | 31.08093 | 31.17858 | 0.000151 |
| 2 | 16.1 | 3.14 | 36.1 | 12.31967 | 39.41545 | 0.000307 |
| 3 | 21.58 | 3.48 | 28.4 | 1.1614 | 48.78522 | 0.000539 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.9971 | 2.7 | 1.7725 / 49.6 | element 1 |
| 2 | 19.8432 | 3.9342 | air |  |
| 3 | 23.5755 | 2.9 | 1.8061 / 40.92 | element 2 |
| 4 | 12.7136 | 9.2523 | air | asphere |
| 5 | -187.9502 | 1.65 | 1.8044 / 39.59 | element 3 |
| 6 | 35.7083 | 5.8602 | air |  |
| 7 | 49.4731 | 4.1297 | 1.74077 / 27.79 | element 4 |
| 8 | -70.428 | 4.90179 | air |  |
| 9 | -54.6099 | 1.6 | 1.883 / 40.76 | element 5 |
| 10 | -278.977 | 0.0838 | air |  |
| 11 | 95.8088 | 2.9377 | 1.78472 / 25.68 | element 6 |
| 12 | 346.5293 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 25.3573 | 3.6315 | 1.53172 / 48.84 | element 7 |
| 15 | -52.9963 | 6.4475 | air |  |
| 16 | -61.0441 | 3.1275 | 1.48749 / 70.23 | element 8 |
| 17 | -15.8985 | 1.6782 | 1.83481 / 42.72 | element 9 |
| 18 | 305.973 | 0.3071 | air |  |
| 19 | 32.1687 | 9.4367 | 1.58913 / 61.14 | element 10, asphere |
| 20 | -23.3127 | 0.2016 | air | asphere |
| 21 | -43.2385 | 1.3987 | 1.8044 / 39.59 | element 11 |
| 22 | 24.1298 | 7.9524 | 1.48749 / 70.23 | element 12 |
| 23 | -18.5139 | d23 | air |  |
| 24 | infinity | 4.65 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.0594 | 2.7803E-05 | 2.6653E-08 | 1.2883E-10 | -4.5315E-13 |
| 19 | -3.9272 | 1.9632E-07 | -1.6423E-09 | 6.5837E-10 | -4.6274E-12 |
| 20 | -1.4876 | 2.3962E-05 | 3.2194E-10 | -6.9462E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.28 | mm | 0.0451 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 16.1 | mm | 0.0644 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 21.58 | mm | 0.0863 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
