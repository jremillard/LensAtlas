# Zoom lens, 9 elements, 1 to 3 mm, f/2.5 to 4.51

- lens: US6744564B2/example-1
- source: US6744564B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3
- f_number: 2.5 to 4.51
- half_field_deg: 32.51 to 11.69
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 9 elements and 2 aspheric surfaces. The focal length is 1 to 3 mm at f/2.5 to
4.51, with a half field of 32.51 to 11.69 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.5 | 32.51 | 3.03 | 0.4 | 0.88 | -0.008284381 |
| 2 | 1.732 | 3.3 | 19.97 | 1.43 | 1.87 | 0.56 | -0.005686161 |
| 3 | 3 | 4.51 | 11.69 | 0.34 | 3.62 | 0.34 | -0.009247166 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.022 | 0.22 | 1.7432 / 49.34 | element 1 |
| 2 | 1.616 | 0.14 | air | asphere |
| 3 | 2.913 | 0.15 | 1.7725 / 49.6 | element 2 |
| 4 | 1.304 | 0.33 | air |  |
| 5 | 1.814 | 0.43 | 1.84666 / 23.78 | element 3 |
| 6 | 4.242 | d6 | air |  |
| 7 | infinity | 0.15 | air | stop |
| 8 | 0.926 | 0.4 | 1.8061 / 40.92 | element 4, asphere |
| 9 | 5.825 | 0.15 | 1.84666 / 23.78 | element 5 |
| 10 | 0.83 | 0.31 | air |  |
| 11 | 4.641 | 0.28 | 1.72916 / 54.68 | element 6 |
| 12 | -2.815 | d12 | air |  |
| 13 | 3.532 | 0.31 | 1.6968 / 55.53 | element 7 |
| 14 | -32.824 | d14 | air |  |
| 15 | infinity | 0.27 | 1.54771 / 62.84 | element 8 |
| 16 | infinity | 0.15 | air |  |
| 17 | infinity | 0.15 | 1.51633 / 64.14 | element 9 |
| 18 | infinity | 0.19 | air |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -4.00774E-02 | -6.32914E-03 | -8.21616E-03 | 6.42064E-04 |
| 8 | 0 | -6.45705E-02 | -1.92709E-02 | -1.10326E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 1.732 | mm | 0.00693 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 3 | mm | 0.012 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given for a focal length of 1 mm at the wide end; it prints lengths with two or three
  decimals only.
- The text also prints spaces for a near object without its distance; they are not given here.
- The table was read by an AI from the text of the patent and traced before it was taken.
