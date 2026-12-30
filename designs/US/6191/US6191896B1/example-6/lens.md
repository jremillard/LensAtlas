# Zoom lens, 8 elements, 4.1 to 11.9 mm, f/2.8 to 5.1

- lens: US6191896B1/example-6
- source: US6191896B1
- example: Example 6 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.1 to 11.9
- f_number: 2.8 to 5.1
- half_field_deg: 37.95 to 15.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 8 elements and 2 aspheric surfaces. The focal length is 4.1 to 11.9 mm at f/2.8 to
5.1, with a half field of 37.95 to 15.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d11 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.1 | 2.8 | 37.95 | 1.58 | 8.83 | 0.7 | 3.3 | 0.8 | 2.54572 |
| 2 | 8.5 | not given | not given | 4.3 | 1.98 | 2.28 | 1.72 | 4.93 | 2.495761 |
| 3 | 11.9 | 5.1 | 15.05 | 3.14 | 0.8 | 3.2 | 0.8 | 7.27 | 2.436562 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.611 | 1 | 1.615706 / 59.3 | element 1 |
| 2 | 7.441 | d2 | air |  |
| 3 | 18.502 | 1 | 1.681771 / 56.1 | element 2 |
| 4 | 4.101 | 1.23 | air |  |
| 5 | 7.347 | 1.54 | 1.847 / 23.8 | element 3, asphere |
| 6 | 8.024 | d6 | air |  |
| 7 | 14.161 | 1.53 | 1.493392 / 69.6 | element 4 |
| 8 | -9.458 | 0.2 | air |  |
| 9 | 5.043 | 1.54 | 1.487 / 70.4 | element 5 |
| 10 | 51.806 | 0.7 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -12.871 | 1 | 1.787723 / 26.1 | element 6 |
| 13 | 13.916 | d13 | air |  |
| 14 | 6.224 | 1.52 | 1.583126 / 59.4 | element 7 |
| 15 | -176.009 | d15 | air | asphere |
| 16 | infinity | 3 | 1.51633 / 64.2 | element 8 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 5.08068E-04 | 6.0987E-05 | -3.56496E-06 | 2.56696E-07 |
| 15 | 0 | 2.314E-03 | 1.28871E-04 | -2.61705E-05 | 2.00178E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.1 | mm | 0.0164 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 8.5 | mm | 0.034 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 11.9 | mm | 0.0476 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
