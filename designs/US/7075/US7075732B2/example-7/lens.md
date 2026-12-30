# Zoom lens, 7 elements, 7.84 to 30.176 mm, f/2.8 to 4.9

- lens: US7075732B2/example-7
- source: US7075732B2
- example: Example 7 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.84 to 30.176
- f_number: 2.8 to 4.9
- half_field_deg: 30.75 to 8.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system, and imaging system
incorporating the same". It has 7 elements and 2 aspheric surfaces. The focal length is 7.84 to
30.176 mm at f/2.8 to 4.9, with a half field of 30.75 to 8.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 7.84 | 2.8 | 30.75 | 29.24 | 3.55 | 5.04 | 0.6543382 |
| 2 | 15.493 | 3.85 | 16.1 | 12.49 | 13.22 | 4 | 0.6206099 |
| 3 | 30.176 | 4.9 | 8.4 | 3.1 | 28.68 | 4.1 | 0.5839193 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.048 | 2 | 1.804 / 46.57 | element 1 |
| 2 | 8.847 | 3.52 | air | asphere |
| 3 | 15.019 | 2.6 | 1.80518 / 25.42 | element 2 |
| 4 | 34.932 | d4 | air |  |
| 5 | infinity | 0.3 | air | stop |
| 6 | 17.789 | 1.92 | 1.6935 / 53.21 | element 3, asphere |
| 7 | -62.142 | 0.1 | air |  |
| 8 | 7.284 | 2.3 | 1.618 / 63.33 | element 4 |
| 9 | 15.673 | 2.5 | 1.84666 / 23.78 | element 5 |
| 10 | 5.221 | 2.6 | air |  |
| 11 | 29.011 | 1.15 | 1.51742 / 52.43 | element 6 |
| 12 | 482171.189 | d12 | air |  |
| 13 | 26 | 2.47 | 1.48749 / 70.23 | element 7 |
| 14 | -26 | d14 | air |  |
| 15 | infinity | 0.96 | 1.54771 / 62.84 | plate |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.581 | -9.74609E-11 | 6.60366E-08 | -1.64695E-09 |
| 6 | 0 | -3.89622E-05 | -2.55361E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.84 | mm | 0.0314 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 15.493 | mm | 0.062 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 30.176 | mm | 0.121 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
