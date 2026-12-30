# Zoom lens, 2 elements, 3.2 to 6.4 mm, f/3.578 to 4.016

- lens: US6359738B1/example-1
- source: US6359738B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.2 to 6.4
- f_number: 3.578 to 4.016
- half_field_deg: 34.2 to 17
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-group zoom lens system and display
device having phototaking function". It has 2 elements and one aspheric surface. The focal length is
3.2 to 6.4 mm at f/3.578 to 4.016, with a half field of 34.2 to 17 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 |
|---|---|---|---|---|---|
| 1 | 3.2 | 3.578 | 34.2 | 20.0106 | 2.656999 |
| 2 | 4.5 | 3.758 | 24.1 | 9.6059 | 2.991255 |
| 3 | 6.4 | 4.016 | 17 | 2 | 3.479874 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.9657 | 1 | 1.52542 / 55.78 | element 1 |
| 2 | 8.8887 | d2 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | 2.9812 | 5.7403 | 1.52542 / 55.78 | element 2 |
| 5 | -23.9296 | d5 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | 6.1023E-03 | 2.5431E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.2 | mm | 0.0128 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 4.5 | mm | 0.018 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 6.4 | mm | 0.0256 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.657 | mm | 0.05 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.9912 | mm | 0.05 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.4798 | mm | 0.05 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
