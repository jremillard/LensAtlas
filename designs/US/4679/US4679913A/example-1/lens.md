# Zoom lens, 7 elements, 100 to 200 mm, f/3.5 to 5.6

- lens: US4679913A/example-1
- source: US4679913A
- example: Numerical Example 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 200
- f_number: 3.5 to 5.6
- half_field_deg: 31.7 to 17.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for compact cameras, made of a positive front group and a negative rear group.
It is only about a quarter longer than its shortest focal length. It has seven elements. The focal
length is 100 to 200 mm at f/3.5 to f/5.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 100 | 3.5 | 31.7 | 54.93 | 10.29831 |
| 2 | 150 | not given | not given | 25.49 | 66.60916 |
| 3 | 200 | 5.6 | 17.15 | 10.78 | 122.8673 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.13 | 7.43 | 1.60311 / 60.7 | element 1 |
| 2 | 210.53 | 3.93 | air |  |
| 3 | -59.11 | 3.12 | 1.8061 / 40.9 | element 2 |
| 4 | 40.14 | 7.97 | 1.70154 / 41.2 | element 3 |
| 5 | 92.01 | 0.95 | air |  |
| 6 | 147.63 | 7.13 | 1.60311 / 60.7 | element 4 |
| 7 | -49.47 | 0.43 | air |  |
| 8 | 616.09 | 5.53 | 1.60311 / 60.7 | element 5 |
| 9 | -98.23 | d9 | air |  |
| 10 | -59.57 | 9.37 | 1.717 / 47.9 | element 6 |
| 11 | -41.47 | 11.89 | air |  |
| 12 | -40 | 4.57 | 1.60311 / 60.7 | element 7, asphere |
| 13 | -229.68 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 12 | 0 | -3.507E-03 | -2.953E-06 | -2.834E-07 | -3.852E-08 | 6.186E-10 | -5.282E-11 | 2.261E-12 | -2.447E-14 | 2.813E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | Numerical Example 1 in text.md |
| f_3 | focal length | position 3 | 200 | mm | 0.8 | printed | Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms a1 to a5 are those of the powers 2, 4, 6, 8, 10 and b1 to b4 those of 3, 5, 7, 9 (the
  formula is an image in the patent; other Canon patents of these years print it this way). The
  focal lengths follow only with the term a1.
- F-number and field are printed for the ends of the range only.
- The table was read by an AI from the text of the patent and traced before it was taken.
