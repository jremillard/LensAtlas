# Zoom lens, 5 elements, 6.01 to 12.077 mm, f/2.8 to 4.43

- lens: US6865026B2/example-2
- source: US6865026B2
- example: Example 2 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.01 to 12.077
- f_number: 2.8 to 4.43
- half_field_deg: 32.1 to 16.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 5 elements and 5 aspheric surfaces. The focal length is 6.01 to 12.077 mm at f/2.8
to 4.43, with a half field of 32.1 to 16.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.01 | 2.8 | 32.1 | 8.7 | 4.3 | 3.16 | 0.9837543 |
| 2 | 8.437 | 3.52 | 23 | 5.12 | 9.42 | 1.61 | 0.9817809 |
| 3 | 12.077 | 4.43 | 16.3 | 1.46 | 14.34 | 0.37 | 0.9744065 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.497 / 81.54 | element 1 |
| 2 | 7.168 | 2.16 | air |  |
| 3 | infinity | 12.5 | 1.7859 / 44.2 | plate |
| 4 | infinity | 0.1 | air |  |
| 5 | 13.35 | 1.2 | 1.58423 / 30.49 | element 2, asphere |
| 6 | 14.266 | d6 | air | asphere |
| 7 | infinity | 0.5 | air | stop |
| 8 | 5.505 | 2.42 | 1.7433 / 49.33 | element 3, asphere |
| 9 | -17.881 | 0.13 | air | asphere |
| 10 | 11.191 | 0.95 | 1.78472 / 25.68 | element 4 |
| 11 | 3.725 | d11 | air |  |
| 12 | -92.855 | 1.74 | 1.51633 / 64.14 | element 5 |
| 13 | -8.024 | d13 | air | asphere |
| 14 | infinity | 1.44 | 1.54771 / 62.84 | plate |
| 15 | infinity | 0.8 | air |  |
| 16 | infinity | 0.8 | 1.51633 / 64.14 | plate |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.24207E-03 | -1.46468E-05 | 3.63201E-06 | 0 |
| 6 | 0 | 1.14608E-03 | -2.9836E-05 | 6.98137E-06 | 0 |
| 8 | 0 | -1.23629E-03 | -1.0145E-04 | 6.25603E-06 | -1.13189E-06 |
| 9 | 0 | -5.48829E-04 | -8.02445E-05 | 1.81128E-07 | -4.99203E-07 |
| 13 | 0 | 7.76316E-04 | 9.12348E-08 | -1.7408E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.01 | mm | 0.024 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 8.437 | mm | 0.0337 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 12.077 | mm | 0.0483 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first index is printed as "-1.49700"; the sign is a printing fault.
- The patent puts the image 1.00 behind the last plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
