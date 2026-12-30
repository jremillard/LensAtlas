# Zoom lens, 11 elements, 1 to 1.501 mm, f/3.5

- lens: US4159865A/embodiment-iii
- source: US4159865A
- example: Embodiment III, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.501
- f_number: 3.5
- half_field_deg: 43 to 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 11 elements and one
aspheric surface. The focal length is 1 to 1.501 mm at f/3.5, with a half field of 43 to 31.7
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d23 |
|---|---|---|---|---|---|
| 1 | 1 | 3.5 | 43 | 0.8838 | 1.52858 |
| 2 | 1.1714 | 3.5 | not given | 0.498 | 1.65762 |
| 3 | 1.5009 | 3.5 | 31.7 | 0.02 | 1.892844 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.10519 | 0.08333 | 1.6393 / 44.9 | element 1, asphere |
| 2 | 0.99343 | 0.49575 | air |  |
| 3 | -27.08355 | 0.22084 | 1.69896 / 30.1 | element 2 |
| 4 | -6.45838 | 0.01667 | air |  |
| 5 | 24.88625 | 0.08333 | 1.62606 / 39.1 | element 3 |
| 6 | 1.23685 | 0.1734 | air |  |
| 7 | 1.45044 | 0.08805 | 1.67 / 57.4 | element 4 |
| 8 | 0.946 | 0.02791 | air |  |
| 9 | 0.95138 | 0.29771 | 1.72342 / 38 | element 5 |
| 10 | 3.04656 | d10 | air |  |
| 11 | 1.05238 | 0.14826 | 1.60717 / 40.3 | element 6 |
| 12 | -118.71302 | 0.14014 | air |  |
| 13 | infinity | 0.03642 | air | stop |
| 14 | 1.78737 | 0.10159 | 1.60738 / 56.8 | element 7 |
| 15 | 5.70494 | 0.06198 | air |  |
| 16 | 1.96287 | 0.07715 | 1.62299 / 58.2 | element 8 |
| 17 | 12.42392 | 0.08463 | air |  |
| 18 | -0.97642 | 0.13333 | 1.80518 / 25.4 | element 9 |
| 19 | 1.52402 | 0.05417 | air |  |
| 20 | -2.65938 | 0.11667 | 1.72 / 50.2 | element 10 |
| 21 | -0.91615 | 0.02917 | air |  |
| 22 | -7.67927 | 0.10417 | 1.7725 / 49.7 | element 11 |
| 23 | -1.45012 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.5151E-02 | 2.668E-03 | 6.3508E-05 | 4.2858E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment III in text.md |
| f_2 | focal length | position 2 | 1.1714 | mm | 0.006 | printed | lens table of Embodiment III in text.md |
| f_3 | focal length | position 3 | 1.5009 | mm | 0.029 | printed | lens table of Embodiment III in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At position 3 the focal length calculated from the table is 1.6 % shorter than the printed 1.5009.
  The same is true for the other embodiment, so the printed spaces are kept.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
