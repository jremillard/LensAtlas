# Zoom lens, 4 elements, 36 to 49 mm, f/5.6 to 7.62

- lens: US5071235A/embodiment-2
- source: US5071235A
- example: Second Embodiment, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 49
- f_number: 5.6 to 7.62
- half_field_deg: 31 to 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Small type variable focal length lens". It has 4
elements and 3 aspheric surfaces. The focal length is 36 to 49 mm at f/5.6 to 7.62, with a half
field of 31 to 23.4 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 36 | 5.6 | 31 | 21.5 | 10.349912 |
| 2 | 49 | 7.62 | 23.4 | 14.8 | 26.319696 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.825 | 0.8 | 1.587 / 30 | element 1 |
| 2 | 13.855 | 0.5 | air | asphere |
| 3 | 10.423 | 2.5 | 1.492 / 57 | element 2, asphere |
| 4 | 23.505 | 4 | air | asphere |
| 5 | -56.928 | 5.5 | 1.713 / 53.9 | element 3 |
| 6 | -13.458 | d6 | air |  |
| 7 | -24.339 | 1 | 1.6727 / 32.1 | element 4 |
| 8 | 323.36 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 3.69373 | 1.5664E-05 | -5.81988E-09 | 5.35799E-14 | 1.16529E-18 |
| 3 | 2.01413 | -1.90739E-05 | 3.03073E-09 | -2.45431E-14 | -4.57696E-19 |
| 4 | 19.8782 | 2.33857E-05 | -4.16131E-10 | -1.80062E-15 | 1.09292E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Second Embodiment in text.md |
| f_2 | focal length | position 2 | 49 | mm | 0.196 | printed | lens table of Second Embodiment in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is between the two positive meniscus lenses, so between
  surfaces 4 and 5, without a distance. The middle of the space is taken.
