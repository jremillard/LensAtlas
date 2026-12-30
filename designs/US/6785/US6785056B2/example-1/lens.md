# Zoom lens, 8 elements, 4.49823 to 12.9002 mm, f/2.5234 to 4.5401

- lens: US6785056B2/example-1
- source: US6785056B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.49823 to 12.9002
- f_number: 2.5234 to 4.5401
- half_field_deg: 29.1 to 11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Electronic picture taking apparatus having a
zoom lens system". It has 8 elements and 3 aspheric surfaces. The focal length is 4.49823 to 12.9002
mm at f/2.5234 to 4.5401, with a half field of 29.1 to 11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 4.49823 | 2.5234 | 29.1 | 13.32311 | 1.72237 | 1.2 | 1.209108 |
| 2 | 8.69116 | 3.5716 | 16.05 | 4.84747 | 9.30698 | 0.6 | 1.217837 |
| 3 | 12.9002 | 4.5401 | 11 | 1.5 | 15.42999 | 1.2 | 1.208061 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.097 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 5.802 | 2.1 | air |  |
| 3 | -177.9703 | 1.1 | 1.6935 / 53.21 | element 2, asphere |
| 4 | 51.8035 | 0.2 | air |  |
| 5 | 10.6733 | 1.6 | 1.84666 / 23.78 | element 3 |
| 6 | 18.0845 | d6 | air |  |
| 7 | infinity | 1.2 | air | stop |
| 8 | 7.2593 | 1.7 | 1.8061 / 40.92 | element 4, asphere |
| 9 | -18.3091 | 0.2 | air |  |
| 10 | 15.609 | 1.5 | 1.7725 / 49.6 | element 5 |
| 11 | -43.4179 | 0.6 | 1.84666 / 23.78 | element 6 |
| 12 | 5.1331 | d12 | air |  |
| 13 | -41.6479 | 1.5 | 1.48749 / 70.23 | element 7 |
| 14 | -10.1261 | d14 | air |  |
| 15 | 7.2826 | 1.5 | 1.48749 / 70.23 | element 8, asphere |
| 16 | 50 | 0.5 | air |  |
| 17 | infinity | 1.6 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 3.4145E-04 | -1.1843E-05 | 5.7153E-07 |
| 8 | 0 | -6.5802E-04 | 1.2613E-05 | -1.8636E-06 |
| 15 | 0 | -5.3407E-04 | 2.0151E-05 | -1.273E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.49823 | mm | 0.018 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 8.69116 | mm | 0.0348 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 12.9002 | mm | 0.0516 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2092 | mm | 0.05 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2092 | mm | 0.05 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2092 | mm | 0.05 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The patent also prints the spaces for an object at 20 cm. They are not in the table here.
