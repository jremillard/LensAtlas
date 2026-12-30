# Zoom lens, 9 elements, 39.3 to 106.3 mm, f/3.9 to 8.2

- lens: US5815320A/example-10
- source: US5815320A
- example: Example 10 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 106.3
- f_number: 3.9 to 8.2
- half_field_deg: 28.8 to 11.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 1 aspheric
surface. The focal length is 39.3 to 106.3 mm at f/3.9 to 8.2, with a half field of 28.8 to 11.5
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d7 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 39.3 | 3.9 | 28.8 | 1.5 | 3.99 | 17.66 | 7.783839 |
| 2 | 75.239 | not given | not given | 8.73 | 4.23 | 5.62 | 38.25801 |
| 3 | 106.3 | 8.2 | 11.5 | 12.27 | 4.55 | 1.05 | 62.72686 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -47.903 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | -145.503 | 0.15 | air |  |
| 3 | 39.074 | 2.3 | 1.6968 / 55.5 | element 2 |
| 4 | -74.902 | d4 | air |  |
| 5 | -13.834 | 1.2 | 1.51633 / 64.2 | element 3 |
| 6 | -13.829 | 0.7 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -16.903 | 0.8 | 1.48749 / 70.2 | element 4 |
| 9 | 25.98 | 0.93 | air |  |
| 10 | 21.287 | 2.5 | 1.84666 / 23.8 | element 5 |
| 11 | 121.182 | 1.71 | air |  |
| 12 | 29.815 | 1 | 1.84666 / 23.8 | element 6 |
| 13 | 11.39 | 5.17 | 1.58313 / 59.4 | element 7 |
| 14 | -21.338 | d14 | air | asphere |
| 15 | -21.366 | 2.6 | 1.84666 / 23.8 | element 8 |
| 16 | -16.241 | 1.54 | air |  |
| 17 | -17.189 | 1.3 | 1.7725 / 49.6 | element 9 |
| 18 | 702.648 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 14 | 0 | -3.20541E-05 | 2.15045E-05 | 2.30241E-07 | -2.37021E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | Example 10 in text.md |
| f_3 | focal length | position 3 | 106.3 | mm | 0.425 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 36.11, 58.97 and 101.58 as focal lengths over the variable spaces. They belong
  to another example (6): the numbers of the heading, used here, follow from the table.
- The text prints the exponents of the aspheric terms as +9, +10 and 0. The digits of the last two
  terms are those of example 8, so the exponents of example 8 (-5, -7 and -9) are used.
- The text calls surface 10 "R1" (21.287).
- The table was read by an AI from the text of the patent and traced before it was taken.
