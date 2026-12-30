# Zoom lens, 6 elements, 4.519 to 12.894 mm, f/2.67 to 4.55

- lens: US6809879B2/example-3
- source: US6809879B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.519 to 12.894
- f_number: 2.67 to 4.55
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 6 elements and 2 aspheric surfaces. The focal length is 4.519 to 12.894 mm at
f/2.67 to 4.55. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.51871 | 2.6732 | not given | 12.92007 | 2.53628 | 1.4 |
| 2 | 8.69212 | 3.7006 | not given | 5.01579 | 8.88667 | 0.48446 |
| 3 | 12.89425 | 4.5455 | not given | 1.5 | 13.44429 | 0.99163 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.773 | 0.7 | 1.7432 / 49.34 | element 1 |
| 2 | 4.9524 | 2 | air | asphere |
| 3 | 8.0585 | 1.8 | 1.84666 / 23.78 | element 2 |
| 4 | 14.1035 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | 3.9001 | 2.4 | 1.7432 / 49.34 | element 3, asphere |
| 7 | 14 | 0.5 | 1.76182 / 26.52 | element 4 |
| 8 | 3.2874 | 0.4 | air |  |
| 9 | 10.5369 | 1.3 | 1.6968 / 55.53 | element 5 |
| 10 | -19.8468 | d10 | air |  |
| 11 | 28.0501 | 1.8 | 1.48749 / 70.23 | element 6 |
| 12 | -12.6143 | d12 | air |  |
| 13 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 14 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.8 | air |  |
| 16 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.2103 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -7.4225E-04 | 7.6783E-06 | -2.2251E-06 |
| 6 | 0 | -9.8353E-04 | 1.6303E-05 | -8.4179E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.51871 | mm | 0.0181 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 8.69212 | mm | 0.0348 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 12.89425 | mm | 0.0516 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
