# Zoom lens, 12 elements, 29 to 48.4 mm, f/3.6

- lens: US4810072A/example-2
- source: US4810072A
- example: Numerical Example 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29 to 48.4
- f_number: 3.6
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 1 aspheric
surface. The focal length is 29 to 48.4 mm at f/3.6, with a half field of 36.7 degrees. The table
gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d20 | d21 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 36.7 | 30.88 | 0.05 | 2.5 | 35.89321 |
| 2 | 48.4 | not given | not given | 9.781 | 6.027 | 11.521 | 35.94434 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.22 | 3.83 | 1.60311 / 60.7 | element 1 |
| 2 | -543.62 | 0.12 | air |  |
| 3 | 273.38 | 1.89 | 1.834 / 37.2 | element 2 |
| 4 | 20.99 | 6.43 | air |  |
| 5 | -312.07 | 1.53 | 1.7725 / 49.6 | element 3 |
| 6 | 50.62 | 2.38 | air |  |
| 7 | 36.16 | 3.77 | 1.84666 / 23.9 | element 4 |
| 8 | 248.23 | d8 | air |  |
| 9 | 27.87 | 3.57 | 1.6516 / 58.6 | element 5 |
| 10 | 1550.26 | 1.53 | air |  |
| 11 | infinity | 0.82 | air | stop |
| 12 | 27.8 | 3.06 | 1.60311 / 60.7 | element 6 |
| 13 | 44.04 | 0.12 | air |  |
| 14 | 18.94 | 3.06 | 1.60311 / 60.7 | element 7 |
| 15 | 38.06 | 1.36 | air |  |
| 16 | -321.87 | 1.43 | 1.84666 / 23.9 | element 8 |
| 17 | 26.07 | 1.56 | 1.834 / 37.2 | element 9 |
| 18 | 15.86 | 2.45 | air |  |
| 19 | 59.27 | 2.96 | 1.6825 / 44.7 | element 10 |
| 20 | -38.61 | d20 | air | asphere |
| 21 | infinity | d21 | air |  |
| 22 | -106.97 | 1.3 | 1.7859 / 44.2 | element 11 |
| 23 | 108.72 | 4 | 1.53172 / 48.9 | element 12 |
| 24 | -56.33 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 20 | 0 | 1.7506E-06 | -1.5367E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 48.4 | mm | 0.194 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 21 is an opening that cuts off stray light (flare cut); it moves on its own.
- The image distance is not printed.
- The third zoom position (f = 67.8, d8 = 0.757, d20 = 12.113, d21 = 24.952) is left out: there the
  image would move by 4.7 mm, while it stays in place in the other examples. d21 should be about
  20.5.
- The table was read by an AI from the text of the patent and traced before it was taken.
