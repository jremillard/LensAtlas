# Zoom lens, 11 elements, 1 to 9.66 mm, f/1.66 to 2.83

- lens: US6344932B1/example-2
- source: US6344932B1
- example: Example 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.66
- f_number: 1.66 to 2.83
- half_field_deg: 26.55 to 2.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 11 elements and 4 aspheric surfaces. The focal length is 1 to 9.66 mm at f/1.66 to
2.83, with a half field of 26.55 to 2.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 26.55 | 0.14 | 2.21 | 1.26 | 0.61 | 0.7300736 |
| 2 | 5.51 | not given | not given | 1.66 | 0.69 | 0.55 | 1.32 | 0.7115986 |
| 3 | 9.66 | 2.83 | 2.95 | 1.95 | 0.4 | 1.42 | 0.45 | 0.6810474 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.353 | 0.19 | 1.84666 / 23.8 | element 1 |
| 2 | 2.992 | 1.14 | 1.696797 / 55.5 | element 2 |
| 3 | -62.217 | 0.05 | air |  |
| 4 | 2.724 | 0.63 | 1.696797 / 55.5 | element 3 |
| 5 | 6.005 | d5 | air |  |
| 6 | 5.14 | 0.14 | 1.882997 / 40.8 | element 4 |
| 7 | 0.818 | 0.39 | air |  |
| 8 | -0.897 | 0.26 | 1.696797 / 55.5 | element 5, asphere |
| 9 | 5.336 | 0.42 | 1.84666 / 23.8 | element 6 |
| 10 | -4.493 | d10 | air |  |
| 11 | infinity | 0.22 | air | stop |
| 12 | 1.425 | 0.86 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -3.809 | 0.04 | air | asphere |
| 14 | 2.097 | 0.15 | 1.84666 / 23.8 | element 8 |
| 15 | 1.293 | d15 | air |  |
| 16 | 2.856 | 0.61 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -1.944 | 0.14 | 1.84666 / 23.8 | element 10 |
| 18 | -3.474 | d18 | air |  |
| 19 | infinity | 0.82 | 1.51633 / 64.2 | element 11 |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -3.56929 | -4.69396E-01 | 6.28488E-02 | 1.96746E+00 | -6.80955E+00 | 6.69503E+00 |
| 12 | -2.59294 | 5.42937E-02 | -1.12239E-03 | -8.31288E-03 | 2.54413E-03 | 0 |
| 13 | -1.15618 | 2.30523E-02 | 1.02294E-02 | -1.51692E-02 | 5.02812E-03 | 0 |
| 16 | -15.5419 | 6.99685E-02 | -3.21991E-02 | -8.39273E-02 | 1.68744E-01 | -9.8475E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.12 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 5.51 | mm | 0.12 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 9.66 | mm | 0.12 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length of the long end, 9.66, is 1.1 percent shorter than the calculated one.
  The table has only two decimals for the spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
