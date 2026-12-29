# Zoom lens, 7 elements, 8 to 38 mm, f/2.8 to 4.7

- lens: US6975461B2/embodiment-1-lens-table-2
- source: US6975461B2
- example: Embodiment 1 lens table 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 38
- f_number: 2.8 to 4.7
- half_field_deg: 31.4 to 7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 8 to 38 mm at f/2.8 to 4.7, with a half field of 31.4 to 7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 2.8 | 31.4 | 0.61 | 27 | 4.77 | 0.798802 |
| 2 | 18 | 3.5 | 14.2 | 9.07 | 13.59 | 10.6 | 0.796033 |
| 3 | 38 | 4.7 | 7 | 12.98 | 2.91 | 21.49 | 0.791103 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.06 | 3.5 | 1.43875 / 95 | element 1, asphere |
| 2 | -83.806 | d2 | air |  |
| 3 | 146.618 | 0.8 | 1.883 / 40.8 | element 2 |
| 4 | 8.312 | 3.48 | air |  |
| 5 | -17.855 | 0.8 | 1.7725 / 49.6 | element 3 |
| 6 | 80.497 | 0.1 | air |  |
| 7 | 19.831 | 3 | 1.69895 / 30.1 | element 4 |
| 8 | -25.165 | d8 | air |  |
| 9 | 7.757 | 3.3 | 1.497 / 81.6 | element 5, asphere |
| 10 | -21.931 | 0.1 | air | asphere |
| 11 | 11.899 | 3.6 | 1.92286 / 21.3 | element 6 |
| 12 | 5.512 | d12 | air |  |
| 13 | 16.43 | 2.8 | 1.58913 / 61.2 | element 7 |
| 14 | infinity | 6.24 | air |  |
| 15 | infinity | 1.6 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -4.0179E-06 | -2.9658E-08 | 0 |
| 9 | 0 | -3.038E-04 | -8.3596E-07 | -3.1215E-07 |
| 10 | 0 | 2.8981E-05 | 6.5248E-07 | -2.9311E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_3 | focal length | position 3 | 38 | mm | 0.152 | printed | lens table of Embodiment 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
