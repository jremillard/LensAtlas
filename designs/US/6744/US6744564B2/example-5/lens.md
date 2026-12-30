# Zoom lens, 9 elements, 1 to 3 mm, f/2.55 to 4.5

- lens: US6744564B2/example-5
- source: US6744564B2
- example: Example 5 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3
- f_number: 2.55 to 4.5
- half_field_deg: 30.75 to 10.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 9 elements and 2 aspheric surfaces. The focal length is 1 to 3 mm at f/2.55 to
4.5, with a half field of 30.75 to 10.8 degrees. The table gives 3 positions.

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
| 1 | 1 | 2.55 | 30.75 | 2.96 | 0.54 | 0.7 | 0.0113025 |
| 2 | 1.733 | 3.42 | 18.49 | 1.49 | 1.95 | 0.26 | -0.001970785 |
| 3 | 3 | 4.5 | 10.8 | 0.28 | 3.18 | 0.31 | -0.001575279 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.848 | 0.17 | 1.7725 / 49.6 | element 1 |
| 2 | 1.894 | 0.08 | air |  |
| 3 | 2.942 | 0.22 | 1.8061 / 40.74 | element 2, asphere |
| 4 | 1.25 | 0.34 | air |  |
| 5 | 1.735 | 0.35 | 1.84666 / 23.78 | element 3 |
| 6 | 3.718 | d6 | air |  |
| 7 | infinity | 0.14 | air | stop |
| 8 | 0.881 | 0.39 | 1.8061 / 40.74 | element 4, asphere |
| 9 | 3.976 | 0.14 | 1.84666 / 23.78 | element 5 |
| 10 | 0.784 | 0.14 | air |  |
| 11 | 3.751 | 0.27 | 1.72916 / 54.68 | element 6 |
| 12 | -2.716 | d12 | air |  |
| 13 | 3.953 | 0.32 | 1.48749 / 70.23 | element 7 |
| 14 | -5.192 | d14 | air |  |
| 15 | infinity | 0.25 | 1.54771 / 62.84 | element 8 |
| 16 | infinity | 0.14 | air |  |
| 17 | infinity | 0.14 | 1.51633 / 64.14 | element 9 |
| 18 | infinity | 0.17 | air |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.50462E-02 | 1.63662E-02 | -1.06286E-02 | 6.52447E-03 |
| 8 | 0 | -7.41926E-02 | -3.23268E-02 | -1.50837E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 1.733 | mm | 0.00693 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 3 | mm | 0.012 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given for a focal length of 1 mm at the wide end; it prints lengths with two or three
  decimals only.
- The text also prints spaces for a near object without its distance; they are not given here.
- The table was read by an AI from the text of the patent and traced before it was taken.
