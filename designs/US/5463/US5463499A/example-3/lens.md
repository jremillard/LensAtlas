# Zoom lens, 5 elements, 35.85 to 68 mm, f/4.5 to 8.5

- lens: US5463499A/example-3
- source: US5463499A
- example: Example 3 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.85 to 68
- f_number: 4.5 to 8.5
- half_field_deg: 30.5 to 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 5
elements and 5 aspheric surfaces. The focal length is 35.85 to 68 mm at f/4.5 to 8.5, with a half
field of 30.5 to 17.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 35.85 | 4.5 | 30.5 | 8.47 | 11.35 |
| 2 | 50 | 6.3 | 23 | 5.24 | 23.58 |
| 3 | 68 | 8.5 | 17.5 | 3.07 | 39.13 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.076 | 1.7 | 1.80518 / 25.4 | element 1, asphere |
| 2 | 17.353 | 2.54 | air | asphere |
| 3 | 23.11 | 3.5 | 1.51633 / 64.1 | element 2 |
| 4 | -10 | 1.5 | 1.62004 / 36.3 | element 3 |
| 5 | -12.606 | d5 | air | asphere |
| 6 | -16.804 | 2.5 | 1.58547 / 29.9 | element 4, asphere |
| 7 | -12.012 | 4.3 | air |  |
| 8 | -10 | 1.8 | 1.7725 / 49.6 | element 5 |
| 9 | -129.785 | d9 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.8071698E-04 | -3.8820565E-06 | 4.2306964E-08 | 0 |
| 2 | 0 | -8.932763E-04 | -1.5051096E-06 | 7.3608431E-08 | 0 |
| 5 | 0 | 1.1275623E-04 | 2.5817645E-06 | -2.2261271E-08 | 0 |
| 6 | 0 | -2.9921502E-05 | 1.775343E-06 | -4.1314155E-08 | 4.9999999E-10 |
| 9 | 0 | -5.9862508E-05 | 5.7075458E-07 | -5.4521998E-09 | 1.9963241E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.85 | mm | 0.143 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.35 | mm | 0.2151 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 23.58 | mm | 0.3 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 39.13 | mm | 0.408 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The line of A10 has one number for two columns. It is taken for surface 6, not for surface 5: so
  the image is clearly sharper.
- The table was read by an AI from the text of the patent and traced before it was taken.
