# Zoom lens, 7 elements, 7.952 to 27.27 mm, f/2.8 to 4.9

- lens: US7075732B2/example-6
- source: US7075732B2
- example: Example 6 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.952 to 27.27
- f_number: 2.8 to 4.9
- half_field_deg: 30.4 to 9.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system, and imaging system
incorporating the same". It has 7 elements and 3 aspheric surfaces. The focal length is 7.952 to
27.27 mm at f/2.8 to 4.9, with a half field of 30.4 to 9.25 degrees. The table gives 3 positions.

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
| 1 | 7.952 | 2.8 | 30.4 | 22.28 | 4.16 | 5.64 | 0.6087608 |
| 2 | 14.692 | 3.9 | 16.95 | 9.82 | 13.63 | 4 | 0.6234982 |
| 3 | 27.27 | 4.9 | 9.25 | 2.2 | 27.21 | 2.8 | 0.5612188 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21714.389 | 1.3 | 1.8061 / 40.92 | element 1 |
| 2 | 8.162 | 2.87 | air | asphere |
| 3 | 14.791 | 2.4 | 1.84666 / 23.78 | element 2 |
| 4 | 50.672 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 13.33 | 1.9 | 1.6935 / 53.21 | element 3, asphere |
| 7 | -272.159 | 0.1 | air | asphere |
| 8 | 7.488 | 2.1 | 1.618 / 63.33 | element 4 |
| 9 | 17.487 | 2.27 | 1.84666 / 23.78 | element 5 |
| 10 | 5.383 | 1.5 | air |  |
| 11 | 12241145.775 | 1.15 | 1.618 / 63.33 | element 6 |
| 12 | -25.461 | d12 | air |  |
| 13 | 33 | 2 | 1.618 / 63.33 | element 7 |
| 14 | -33 | d14 | air |  |
| 15 | infinity | 0.96 | 1.54771 / 62.84 | plate |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.744 | 1.01099E-11 | 2.55746E-07 | -4.50803E-09 |
| 6 | 0 | -1.07809E-05 | -3.65463E-07 | 0 |
| 7 | 0 | 5.59162E-05 | -1.63843E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.952 | mm | 0.0318 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 14.692 | mm | 0.0588 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 27.27 | mm | 0.109 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
