# Zoom lens, 9 elements, 1 to 3 mm, f/2.55 to 4.5

- lens: US6744564B2/example-6
- source: US6744564B2
- example: Example 6 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3
- f_number: 2.55 to 4.5
- half_field_deg: 30.78 to 10.81
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 9 elements and 2 aspheric surfaces. The focal length is 1 to 3 mm at f/2.55 to
4.5, with a half field of 30.78 to 10.81 degrees. The table gives 3 positions.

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
| 1 | 1 | 2.55 | 30.78 | 2.94 | 0.53 | 0.72 | -0.002217035 |
| 2 | 1.733 | 3.42 | 18.49 | 1.48 | 1.95 | 0.25 | 0.0003849942 |
| 3 | 3 | 4.5 | 10.81 | 0.25 | 3.16 | 0.31 | 0.009402256 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.732 | 0.17 | 1.7725 / 49.6 | element 1 |
| 2 | 1.974 | 0.09 | air |  |
| 3 | 2.976 | 0.22 | 1.8061 / 40.74 | element 2, asphere |
| 4 | 1.25 | 0.33 | air |  |
| 5 | 1.747 | 0.36 | 1.84666 / 23.78 | element 3 |
| 6 | 3.91 | d6 | air |  |
| 7 | infinity | 0.14 | air | stop |
| 8 | 0.878 | 0.39 | 1.8061 / 40.74 | element 4, asphere |
| 9 | 4.472 | 0.14 | 1.84666 / 23.78 | element 5 |
| 10 | 0.784 | 0.14 | air |  |
| 11 | 4.127 | 0.26 | 1.72916 / 54.68 | element 6 |
| 12 | -2.569 | d12 | air |  |
| 13 | 4.461 | 0.32 | 1.48749 / 70.23 | element 7 |
| 14 | -4.461 | d14 | air |  |
| 15 | infinity | 0.25 | 1.54771 / 62.84 | element 8 |
| 16 | infinity | 0.14 | air |  |
| 17 | infinity | 0.14 | 1.51633 / 64.14 | element 9 |
| 18 | infinity | 0.17 | air |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.92391E-02 | 0 | 2.35202E-03 | 1.37638E-03 |
| 8 | 0 | -7.56772E-02 | -5.16916E-02 | -1.05324E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 1.733 | mm | 0.00693 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 3 | mm | 0.012 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given for a focal length of 1 mm at the wide end; it prints lengths with two or three
  decimals only.
- The text also prints spaces for a near object without its distance; they are not given here.
- The table was read by an AI from the text of the patent and traced before it was taken.
