# Zoom lens, 7 elements, 100 to 188.9 mm, f/4 to 5.6

- lens: US4679913A/example-3
- source: US4679913A
- example: Numerical Example 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 188.9
- f_number: 4 to 5.6
- half_field_deg: 31 to 17.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for compact cameras, made of a positive front group and a negative rear group.
It is only about a quarter longer than its shortest focal length. It has seven elements. The focal
length is 100 to 188.9 mm at f/4 to f/5.6.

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
| 1 | 100 | 4 | 31 | 47.66 | 13.29659 |
| 2 | 140 | not given | not given | 23.8 | 58.30885 |
| 3 | 188.9 | 5.6 | 17.65 | 8.35 | 113.3506 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.5 | 10.44 | 1.618 / 63.4 | element 1 |
| 2 | 112.77 | 3.53 | air |  |
| 3 | -63.77 | 5.37 | 1.8044 / 39.6 | element 2 |
| 4 | 39.88 | 7.46 | 1.66755 / 41.9 | element 3 |
| 5 | 216.7 | 0.73 | air |  |
| 6 | 284.61 | 8.56 | 1.618 / 63.4 | element 4 |
| 7 | -67.97 | 0.42 | air |  |
| 8 | 161.84 | 6.57 | 1.618 / 63.4 | element 5 |
| 9 | -94.24 | d9 | air |  |
| 10 | -52.36 | 6.17 | 1.757 / 47.9 | element 6 |
| 11 | -44.12 | 17.28 | air |  |
| 12 | -36.95 | 4.44 | 1.60311 / 60.7 | element 7 |
| 13 | 332.43 | d13 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 13 | 0 | -3.337E-03 | 3.551E-07 | -1.878E-07 | 1.204E-08 | -6.771E-11 | 4.151E-12 | -2.614E-13 | -5.406E-15 | 1.339E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 140 | mm | 0.56 | printed | Numerical Example 3 in text.md |
| f_3 | focal length | position 3 | 188.9 | mm | 0.756 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms a1 to a5 are those of the powers 2, 4, 6, 8, 10 and b1 to b4 those of 3, 5, 7, 9 (the
  formula is an image in the patent; other Canon patents of these years print it this way). The
  focal lengths follow only with the term a1.
- F-number and field are printed for the ends of the range only.
- The table was read by an AI from the text of the patent and traced before it was taken.
