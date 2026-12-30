# Zoom lens, 12 elements, 3.75 to 36.48 mm, f/1.85 to 2.63

- lens: US6606202B2/example-7
- source: US6606202B2
- example: Example 7 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.75 to 36.48
- f_number: 1.85 to 2.63
- half_field_deg: 30.95 to 3.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and optical apparatus using
the same". It has 12 elements and 3 aspheric surfaces. The focal length is 3.75 to 36.48 mm at
f/1.85 to 2.63, with a half field of 30.95 to 3.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.75 | 1.85 | 30.95 | 0.6 | 10.3 | 4.22 | 3.42 | 1.788349 |
| 2 | 8.96 | not given | not given | 5.45 | 5.45 | 1.89 | 5.75 | 1.785072 |
| 3 | 36.48 | 2.63 | 3.55 | 10.3 | 0.59 | 4.54 | 3.1 | 1.808857 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.219 | 1 | 1.84666 / 23.9 | element 1 |
| 2 | 13.909 | 5.05 | 1.60311 / 60.6 | element 2 |
| 3 | -58.975 | 0.17 | air |  |
| 4 | 13.442 | 2.49 | 1.883 / 40.8 | element 3 |
| 5 | 49.007 | d5 | air |  |
| 6 | 46.478 | 0.5 | 1.883 / 40.8 | element 4 |
| 7 | 3.872 | 2 | air |  |
| 8 | -6.02 | 0.5 | 1.6691 / 55.4 | element 5, asphere |
| 9 | 5.068 | 2.03 | 1.84666 / 23.9 | element 6 |
| 10 | -58.52 | d10 | air |  |
| 11 | 8.643 | 1.8 | 1.8061 / 40.7 | element 7, asphere |
| 12 | -565.779 | 0.9 | air |  |
| 13 | infinity | 0.9 | air | stop |
| 14 | 17.755 | 0.5 | 1.84666 / 23.9 | element 8 |
| 15 | 5.706 | 2.01 | 1.48749 / 70.2 | element 9 |
| 16 | 99.482 | d16 | air |  |
| 17 | 11.821 | 2.59 | 1.58313 / 59.4 | element 10, asphere |
| 18 | -6.181 | 0.5 | 1.84666 / 23.9 | element 11 |
| 19 | -10.379 | d19 | air |  |
| 20 | infinity | 3.6 | 1.51633 / 64.1 | element 12 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.12914 | 1.3372E-05 | -1.6859E-05 | -1.8417E-06 | -2.1736E-07 |
| 11 | -0.92616 | -5.5199E-05 | 3.4183E-06 | -3.7245E-07 | 1.3773E-08 |
| 17 | -5.9992 | 5.8365E-05 | 4.8033E-06 | -1.3664E-06 | 7.7664E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.75 | mm | 0.015 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 8.96 | mm | 0.0358 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 36.48 | mm | 0.146 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
