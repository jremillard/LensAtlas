# Zoom lens, 12 elements, 5.7 to 54.95 mm, f/2.88 to 3.06

- lens: US7057818B2/example-3
- source: US7057818B2
- example: Numerical example 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.7 to 54.95
- f_number: 2.88 to 3.06
- half_field_deg: 30.25 to 3.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 12 elements and 1 aspheric surface. The focal length is 5.7 to 54.95 mm at f/2.88 to
3.06, with a half field of 30.25 to 3.45 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.7 | 2.88 | 30.25 | 0.8 | 22.89 | 4.4 | 5.88 | 2.2 | 7.347931 |
| 2 | 28.04 | not given | not given | 18.27 | 6.45 | 0.868 | 4.88 | 6.75 | 7.340537 |
| 3 | 54.95 | 3.06 | 3.45 | 23.57 | 1.82 | 1.399 | 8.84 | 2.25 | 7.344538 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.362 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 28.923 | 4.1 | 1.48749 / 70.2 | element 2 |
| 3 | -161.49 | 0.2 | air |  |
| 4 | 25.004 | 2.8 | 1.772499 / 49.6 | element 3 |
| 5 | 73.138 | d5 | air |  |
| 6 | 44.14 | 0.7 | 1.834 / 37.2 | element 4 |
| 7 | 6.64 | 3.13 | air |  |
| 8 | -18.987 | 0.6 | 1.806098 / 40.9 | element 5 |
| 9 | 32.22 | 0.66 | air |  |
| 10 | 16.269 | 2.5 | 1.84666 / 23.9 | element 6 |
| 11 | -22.26 | 0.6 | 1.772499 / 49.6 | element 7 |
| 12 | 346.847 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 9.187 | 2.6 | 1.583126 / 59.4 | element 8, asphere |
| 15 | -421.284 | 2.16 | air |  |
| 16 | 17.477 | 0.6 | 1.761821 / 26.5 | element 9 |
| 17 | 8.326 | 0.82 | air |  |
| 18 | 63.679 | 1.4 | 1.48749 / 70.2 | element 10 |
| 19 | -32.982 | 1.11 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 16.607 | 2.6 | 1.696797 / 55.5 | element 11 |
| 22 | -16.607 | 0.6 | 1.84666 / 23.9 | element 12 |
| 23 | -82.933 | d23 | air |  |
| 24 | infinity | 2.2 | 1.51633 / 64.1 | plate |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0.00418198 | -2.368E-05 | -8.1624E-05 | -3.62525E-05 | 9.59434E-06 | -1.27944E-06 | 5.64188E-08 | -7.69897E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.7 | mm | 0.0228 | printed | Numerical example 3 in text.md |
| f_2 | focal length | position 2 | 28.04 | mm | 0.112 | printed | Numerical example 3 in text.md |
| f_3 | focal length | position 3 | 54.95 | mm | 0.22 | printed | Numerical example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the space D13 behind the stop only once, 4.4. It fits the shortest focal length
  only. The text says that the stop stays in place while the lens groups move, so this space varies;
  its values for the other two positions, 0.868 and 1.399, are calculated here from the printed
  focal lengths. With them the image stays in place within 0.02 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
