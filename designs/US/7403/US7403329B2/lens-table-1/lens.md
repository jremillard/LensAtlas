# Zoom lens, 6 elements, 4.539 to 12.901 mm, f/2.54 to 4.49

- lens: US7403329B2/lens-table-1
- source: US7403329B2
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.539 to 12.901
- f_number: 2.54 to 4.49
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic imaging apparatus". It has 6 elements
and 2 aspheric surfaces. The focal length is 4.539 to 12.901 mm at f/2.54 to 4.49. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 |
|---|---|---|---|---|---|---|
| 1 | 4.5393 | 2.5426 | not given | 10.23627 | 5.18649 | 1.35264 |
| 2 | 8.6924 | 3.5056 | not given | 3.79486 | 10.56797 | 1.35528 |
| 3 | 12.90055 | 4.4907 | not given | 1.5 | 16.02634 | 1.35529 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.4577 | 0.7 | 1.7432 / 49.34 | element 1 |
| 2 | 3.9727 | 2 | air | asphere |
| 3 | 7.8813 | 1.8 | 1.84666 / 23.78 | element 2 |
| 4 | 15.2512 | d4 | air |  |
| 5 | infinity | -0.2989 | air | stop |
| 6 | 4.1711 | 2.4 | 1.7432 / 49.34 | element 3, asphere |
| 7 | 14 | 0.5 | 1.84666 / 23.78 | element 4 |
| 8 | 4.0392 | 0.4 | air |  |
| 9 | 17.9917 | 1.3 | 1.6968 / 55.53 | element 5 |
| 10 | -9.036 | d10 | air |  |
| 11 | 10.0255 | 1.4 | 1.48749 / 70.23 | element 6 |
| 12 | infinity | 0.6 | 1.48749 / 70.23 |  |
| 13 | infinity | 1.8 | air |  |
| 14 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.8236E-03 | 2.4632E-05 | -1.0007E-05 |
| 6 | 0 | -1.0581E-03 | -2.1424E-05 | -2.7764E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5393 | mm | 0.0182 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 8.6924 | mm | 0.0348 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 12.90055 | mm | 0.0516 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
