# Zoom lens, 10 elements, 39.26 to 106.39 mm, f/4.11 to 8.28

- lens: US5815320A/example-4
- source: US5815320A
- example: Example 4 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.26 to 106.39
- f_number: 4.11 to 8.28
- half_field_deg: 28.85 to 11.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 1 aspheric
surface. The focal length is 39.26 to 106.39 mm at f/4.11 to 8.28, with a half field of 28.85 to
11.45 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d7 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 39.26 | 4.11 | 28.85 | 0.8 | 3.62 | 13.75 | 7.163665 |
| 2 | 55.003 | not given | not given | 3.3 | 5.49 | 8.42 | 19.78556 |
| 3 | 106.39 | 8.28 | 11.45 | 14.26 | 7.35 | 0.79 | 53.40609 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -65.421 | 1.2 | 1.80518 / 25.4 | element 1 |
| 2 | -269.332 | 0.15 | air |  |
| 3 | 30.81 | 2.36 | 1.60311 / 60.7 | element 2 |
| 4 | -334.589 | d4 | air |  |
| 5 | 271.854 | 1.2 | 1.49171 / 57.4 | element 3 |
| 6 | -452.343 | 1.16 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -14.877 | 0.82 | 1.51633 / 64.2 | element 4 |
| 9 | 40.105 | 1.3 | air |  |
| 10 | 26.105 | 1.98 | 1.80518 / 25.4 | element 5 |
| 11 | -75.391 | 1.48 | air |  |
| 12 | 46.177 | 1 | 1.84666 / 23.8 | element 6 |
| 13 | 12.039 | 4.96 | 1.58313 / 59.4 | element 7 |
| 14 | -18.62 | d14 | air | asphere |
| 15 | -23.928 | 2.6 | 1.84666 / 23.8 | element 8 |
| 16 | -17.982 | 0.19 | air |  |
| 17 | -26.178 | 1.3 | 1.6968 / 55.5 | element 9 |
| 18 | -415.88 | 4.06 | air |  |
| 19 | -19.798 | 1.5 | 1.6968 / 55.5 | element 10 |
| 20 | -59.681 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | 3.0443E-05 | 1.27917E-07 | -1.51041E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.26 | mm | 0.157 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 106.39 | mm | 0.426 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Three signs are wrong or lost in the text: it prints R12 = "-46 177", R13 = -12.039 and R19 = "19
  798". With 46.177, 12.039 and -19.798, the signs of the other examples, the focal lengths 39.26
  and 106.39 of the heading follow.
- The focal lengths over the variable spaces (39.14, 80.01 and 106.80) are those of example 3; the
  ends are taken from the heading. The last variable space is called D13 there, it is D14.
- The table was read by an AI from the text of the patent and traced before it was taken.
