# Zoom lens, 9 elements, 1 to 3 mm, f/2.5 to 4.5

- lens: US6744564B2/example-2
- source: US6744564B2
- example: Example 2 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3
- f_number: 2.5 to 4.5
- half_field_deg: 33.08 to 11.73
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 9 elements and 2 aspheric surfaces. The focal length is 1 to 3 mm at f/2.5 to 4.5,
with a half field of 33.08 to 11.73 degrees. The table gives 3 positions.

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
| 1 | 1 | 2.5 | 33.08 | 3.03 | 0.38 | 0.83 | -0.01401878 |
| 2 | 1.732 | 3.14 | 20.12 | 1.17 | 1.38 | 0.78 | -0.02161877 |
| 3 | 3 | 4.5 | 11.73 | 0.27 | 3.35 | 0.32 | -0.02481162 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.447 | 0.19 | 1.7859 / 44.2 | element 1 |
| 2 | 1.843 | 0.11 | air |  |
| 3 | 3.105 | 0.24 | 1.7432 / 49.34 | element 2, asphere |
| 4 | 1.33 | 0.28 | air |  |
| 5 | 1.814 | 0.51 | 1.80518 / 25.42 | element 3 |
| 6 | 5.663 | d6 | air |  |
| 7 | infinity | 0.15 | air | stop |
| 8 | 0.918 | 0.4 | 1.8061 / 40.92 | element 4, asphere |
| 9 | 5.48 | 0.15 | 1.84666 / 23.78 | element 5 |
| 10 | 0.826 | 0.22 | air |  |
| 11 | 4.528 | 0.21 | 1.6935 / 53.21 | element 6 |
| 12 | -2.567 | d12 | air |  |
| 13 | 4.061 | 0.35 | 1.48749 / 70.23 | element 7 |
| 14 | -4.932 | d14 | air |  |
| 15 | infinity | 0.27 | 1.54771 / 62.84 | element 8 |
| 16 | infinity | 0.15 | air |  |
| 17 | infinity | 0.15 | 1.51633 / 64.14 | element 9 |
| 18 | infinity | 0.19 | air |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.86501E-02 | -3.71941E-03 | 8.721E-03 | 4.6118E-05 |
| 8 | 0 | -6.63342E-02 | -5.50821E-02 | -4.32431E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 1.732 | mm | 0.00693 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 3 | mm | 0.012 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given for a focal length of 1 mm at the wide end; it prints lengths with two or three
  decimals only.
- The text also prints spaces for a near object without its distance; they are not given here.
- The table was read by an AI from the text of the patent and traced before it was taken.
