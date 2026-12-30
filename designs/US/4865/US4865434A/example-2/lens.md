# Zoom lens, 14 elements, 36.2 to 151.5 mm, f/3.6 to 4.9

- lens: US4865434A/example-2
- source: US4865434A
- example: Example 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 151.5
- f_number: 3.6 to 4.9
- half_field_deg: 31.5 to 8.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens capable of selecting a focal length
beyond a standard focal length range". It has 14 elements and 2 aspheric surfaces. The focal length
is 36.2 to 151.5 mm at f/3.6 to 4.9, with a half field of 31.5 to 8.1 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d23 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 3.6 | 31.5 | 2.51 | 26.57 | 0.71 | 3.02 | 50.46802 |
| 2 | 101.8 | not given | not given | 20.43 | 8.65 | 8.95 | 13.9 | 50.51756 |
| 3 | 151.5 | 4.9 | 8.1 | 28.08 | 1 | 8.95 | 13.9 | 50.56151 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.62 | 2.29 | 1.80518 / 25.4 | element 1 |
| 2 | 55.2 | 8.86 | 1.51633 / 64.1 | element 2 |
| 3 | -145.97 | 0.12 | air |  |
| 4 | 43.08 | 4.07 | 1.60311 / 60.7 | element 3 |
| 5 | 141.28 | d5 | air |  |
| 6 | 973.31 | 0.86 | 1.883 / 40.8 | element 4, asphere |
| 7 | 18.54 | 4.3 | air |  |
| 8 | -46.41 | 1.17 | 1.883 / 40.8 | element 5 |
| 9 | 144.09 | 0.02 | air |  |
| 10 | 33.03 | 4.57 | 1.84666 / 23.9 | element 6 |
| 11 | -39.32 | 0.74 | air |  |
| 12 | -25.87 | 1.17 | 1.816 / 46.6 | element 7 |
| 13 | -167.89 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 62.9 | 3 | 1.6516 / 58.6 | element 8 |
| 16 | -85.49 | 0.1 | air |  |
| 17 | 49.49 | 3 | 1.6968 / 55.5 | element 9 |
| 18 | 85.26 | 0.1 | air |  |
| 19 | 21.71 | 10.85 | 1.53358 / 51.6 | element 10 |
| 20 | -93.41 | 1.4 | 1.84666 / 23.9 | element 11 |
| 21 | 21.03 | 1.4 | air |  |
| 22 | 127.73 | 3.3 | 1.60342 / 38 | element 12 |
| 23 | -39.37 | d23 | air | asphere |
| 24 | infinity | d24 | air |  |
| 25 | -20.96 | 1.1 | 1.804 / 46.6 | element 13 |
| 26 | 90.07 | 5.13 | 1.744 / 44.7 | element 14 |
| 27 | -21.26 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | 0 | -2.133E-07 | 5.057E-09 |
| 23 | 0 | 1.308E-05 | 1.007E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 101.8 | mm | 0.407 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 151.5 | mm | 0.606 | printed | Example 2 in text.md |
| f_g1 | focal length, surfaces 1 to 5 |  | 68.38 | mm | 0.2735 | printed | lens table of Example 2 in text.md |
| f_g2 | focal length, surfaces 6 to 13 |  | -19.11 | mm | 0.0764 | printed | lens table of Example 2 in text.md |
| f_g3 | focal length, surfaces 15 to 23 |  | 31.17 | mm | 0.1247 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 24 is a movable stop against stray light. It is plane and in air here.
- The table was read by an AI from the text of the patent and traced before it was taken.
