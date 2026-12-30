# Zoom lens, 6 elements, 39.18 to 87 mm, f/3.6 to 8

- lens: US5463499A/example-8
- source: US5463499A
- example: Example 8 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.18 to 87
- f_number: 3.6 to 8
- half_field_deg: 28.2 to 13.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 6
elements and 5 aspheric surfaces. The focal length is 39.18 to 87 mm at f/3.6 to 8, with a half
field of 28.2 to 13.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.18 | 3.6 | 28.2 | 7.9 | 12.81 |
| 2 | 65 | 5.9 | 18.2 | 3.29 | 33.57 |
| 3 | 87 | 8 | 13.9 | 1.52 | 51.26 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -69.265 | 1.5 | 1.801 / 35 | element 1, asphere |
| 2 | 108.973 | 2.8 | 1.60311 / 60.7 | element 2 |
| 3 | -43.268 | 6.49 | air | asphere |
| 4 | 38.453 | 4 | 1.55963 / 61.2 | element 3, asphere |
| 5 | -9 | 1.5 | 1.83481 / 42.7 | element 4 |
| 6 | -14.802 | d6 | air |  |
| 7 | -105.868 | 3.15 | 1.58547 / 29.9 | element 5, asphere |
| 8 | -26.948 | 4.69 | air |  |
| 9 | -10.612 | 1.5 | 1.7725 / 49.6 | element 6 |
| 10 | 1012.067 | d10 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.44226E-04 | -3.88663E-07 | 0 | 5.73274E-11 |
| 3 | 0 | -1.67675E-04 | 0 | 5.03068E-09 | 0 |
| 4 | 0 | -2.28439E-05 | -2.03169E-07 | 1.03343E-08 | 0 |
| 7 | 0 | 2.45164E-05 | 8.64192E-07 | -1.53374E-08 | 1.47264E-10 |
| 10 | 0 | -3.5996E-05 | 3.17274E-07 | -2.99308E-09 | 1.05573E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.18 | mm | 0.157 | printed | Example 8 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 12.81 | mm | 0.23508 | printed | Example 8 in text.md |
| f_2 | focal length | position 2 | 65 | mm | 0.26 | printed | Example 8 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 33.57 | mm | 0.39 | printed | Example 8 in text.md |
| f_3 | focal length | position 3 | 87 | mm | 0.348 | printed | Example 8 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 51.26 | mm | 0.522 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The line of A10 has one number for two columns. It is taken for surface 7, not for surface 4: so
  the image is clearly sharper. The A10 of the line above belongs to surface 1 (with surface 3 the
  image gets worse).
- The table was read by an AI from the text of the patent and traced before it was taken.
