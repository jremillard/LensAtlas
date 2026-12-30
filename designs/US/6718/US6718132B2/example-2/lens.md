# Zoom lens, 17 elements, 5.496 to 31.029 mm, f/2.63 to 3.91

- lens: US6718132B2/example-2
- source: US6718132B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.496 to 31.029
- f_number: 2.63 to 3.91
- half_field_deg: 32.49 to 6.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera apparatus and portable
information terminal apparatus". It has 17 elements and 5 aspheric surfaces. The focal length is
5.496 to 31.029 mm at f/2.63 to 3.91, with a half field of 32.49 to 6.44 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.496 | 2.63 | 32.489 | 1.476 | 12.182 | 7.287 | 2.499 | 2.659 |
| 2 | 13.193 | not given | not given | 7.03 | 6.629 | 2.468 | 7.461 | 2.515 |
| 3 | 31.029 | 3.91 | 6.436 | 12.668 | 0.99 | 1.01 | 9.022 | 2.413 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.327 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 17.125 | 3.083 | 1.48749 / 70.4 | element 2 |
| 3 | 177.033 | 0.1 | air |  |
| 4 | 21.6 | 2.134 | 1.8042 / 46.5 | element 3 |
| 5 | 255.462 | d5 | air |  |
| 6 | -20.73 | 0.04 | 1.5194 / 52.1 | element 4, asphere |
| 7 | -31.238 | 0.8 | 1.8061 / 33.3 | element 5 |
| 8 | 6.709 | 1.904 | air |  |
| 9 | -12.18 | 0.8 | 1.48749 / 70.4 | element 6 |
| 10 | 10.48 | 1.805 | 1.84666 / 23.8 | element 7 |
| 11 | -64.972 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 11.132 | 0.04 | 1.5194 / 52.1 | element 8, asphere |
| 14 | 11.064 | 1.129 | 1.58913 / 61.3 | element 9 |
| 15 | 17.841 | d15 | air |  |
| 16 | 8.034 | 0.08 | 1.5194 / 52.1 | element 10, asphere |
| 17 | 8.803 | 2.757 | 1.48749 / 70.4 | element 11 |
| 18 | -23.535 | 0.489 | air |  |
| 19 | 19.515 | 0.04 | 1.5194 / 52.1 | element 12, asphere |
| 20 | 22.991 | 1.715 | 1.58913 / 61.3 | element 13 |
| 21 | -30.463 | 0.1 | air |  |
| 22 | 15.964 | 1.408 | 1.64769 / 33.8 | element 14 |
| 23 | 71.516 | 0.8 | 1.84666 / 23.8 | element 15 |
| 24 | 5.155 | d24 | air |  |
| 25 | 10.168 | 2.216 | 1.48749 / 70.4 | element 16 |
| 26 | -30.672 | 0.04 | 1.5194 / 52.1 | element 17 |
| 27 | -37.562 | d27 | air | asphere |
| 28 | infinity | 0.927 | 1.54892 / 69.3 |  |
| 29 | infinity | 0.8 | air |  |
| 30 | infinity | 0.5 | 1.5 / 64 |  |
| 31 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.52605E-04 | -6.88402E-06 | 1.17635E-07 | -1.12305E-09 |
| 13 | -3.48618 | 2.15747E-04 | -1.09049E-05 | 1.31234E-06 | -6.96078E-08 |
| 16 | -1.1847 | -1.54271E-05 | 1.52593E-06 | -1.6349E-07 | 9.46817E-10 |
| 19 | -10.36925 | -1.14874E-04 | -4.06197E-06 | 2.81367E-07 | -6.4564E-10 |
| 27 | 0 | -1.36885E-04 | -4.7943E-06 | 2.58969E-07 | -4.22551E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.496 | mm | 0.022 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 13.193 | mm | 0.0528 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 31.029 | mm | 0.124 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
