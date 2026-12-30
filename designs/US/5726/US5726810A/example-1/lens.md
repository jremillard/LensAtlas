# Zoom lens, 5 elements, 31 to 57.9 mm, f/6 to 7

- lens: US5726810A/example-1
- source: US5726810A
- example: EXAMPLE, TABLE 1A to 1C in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 31 to 57.9
- f_number: 6 to 7
- wavelength_um: 0.5461
- reading: AI

## Description

A small zoom lens by Kodak for a compact camera, 31 to 57.9 mm at f/6 to f/7. Three groups,
positive, positive and negative; the front and the rear group move together. Each group has one
aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 31 | 6 | 2.804 | 6.77 | 8.8 |
| 2 | 37.725 | 6.25 | 4.572 | 5.007 | 13.18 |
| 3 | 44.45 | 6.5 | 5.855 | 3.725 | 17.41 |
| 4 | 51.175 | 6.75 | 6.858 | 2.722 | 21.59 |
| 5 | 57.9 | 7 | 7.679 | 1.9 | 25.83 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.682 | 3.2 | 1.519 / 64.41 | element 1, asphere |
| 2 | -71.109 | 1 | 1.668 / 36.07 | element 2 |
| 3 | 24.422 | 4.95 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | -6.5 | 1.53 | 1.595 / 31.17 | element 3 |
| 6 | -7.587 | 0.19 | air | asphere |
| 7 | 42.991 | 3.2 | 1.51 / 61.43 | element 4 |
| 8 | -12.677 | d8 | air |  |
| 9 | -9.611 | 1.5 | 1.623 / 60.56 | element 5, asphere |
| 10 | -714.438 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.0574E-05 | 3.8537E-07 | -4.0782E-08 | 1.7146E-09 | -3.544E-11 | 2.5218E-13 | 2.6456E-15 | -5.1845E-17 |
| 6 | 0 | 7.4391E-05 | 5.7942E-06 | -3.1094E-07 | 1.3769E-08 | -2.5608E-10 | 1.8017E-12 | 0 | 0 |
| 9 | 0 | 2.06E-04 | -4.5804E-06 | 4.9775E-07 | -2.6264E-08 | 7.9831E-10 | -1.3647E-11 | 1.2042E-13 | -4.1389E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31 | mm | 0.35 | printed | EXAMPLE, TABLE 1A to 1C in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.8 | mm | 0.33 | printed | EXAMPLE, TABLE 1A to 1C in text.md |
| f_2 | focal length | position 2 | 37.725 | mm | 0.35 | printed | EXAMPLE, TABLE 1A to 1C in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 13.18 | mm | 0.33 | printed | EXAMPLE, TABLE 1A to 1C in text.md |
| f_3 | focal length | position 3 | 44.45 | mm | 0.35 | printed | EXAMPLE, TABLE 1A to 1C in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 17.41 | mm | 0.33 | printed | EXAMPLE, TABLE 1A to 1C in text.md |
| f_4 | focal length | position 4 | 51.175 | mm | 0.35 | printed | EXAMPLE, TABLE 1A to 1C in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 21.59 | mm | 0.33 | printed | EXAMPLE, TABLE 1A to 1C in text.md |
| f_5 | focal length | position 5 | 57.9 | mm | 0.35 | printed | EXAMPLE, TABLE 1A to 1C in text.md |
| bf_5 | paraxial focus from the last surface | position 5 | 25.83 | mm | 0.33 | printed | EXAMPLE, TABLE 1A to 1C in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with three decimals only, for the green e line. That makes the calculated
  focal lengths up to 0.6 % and the image distances up to 0.23 mm longer than printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
