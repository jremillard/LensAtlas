# Zoom lens, 12 elements, 1 to 15.81 mm, f/1.87 to 3.08

- lens: US7057828B2/example-1
- source: US7057828B2
- example: Numerical example 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 15.81
- f_number: 1.87 to 3.08
- half_field_deg: 22.05 to 1.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 12 elements and 1
aspheric surface. The focal length is 1 to 15.81 mm at f/1.87 to 3.08, with a half field of 22.05 to
1.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.87 | 22.05 | 0.12 | 4.34 | 1.84 | 0.6 | 0.7962549 |
| 2 | 7.18 | not given | not given | 3.6 | 0.86 | 0.69 | 1.75 | 0.7993336 |
| 3 | 15.81 | 3.08 | 1.45 | 4.26 | 0.2 | 2.24 | 0.2 | 0.8039784 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.15 | 0.28 | 1.84666 / 23.9 | element 1 |
| 2 | 4.857 | 1.16 | 1.696797 / 55.5 | element 2 |
| 3 | 112.565 | 0.04 | air |  |
| 4 | 4.836 | 0.65 | 1.772499 / 49.6 | element 3 |
| 5 | 12.649 | d5 | air |  |
| 6 | 7.425 | 0.14 | 1.882997 / 40.8 | element 4 |
| 7 | 1.25 | 0.72 | air |  |
| 8 | -4.043 | 0.14 | 1.882997 / 40.8 | element 5 |
| 9 | 17.697 | 0.06 | air |  |
| 10 | 2.258 | 0.7 | 1.84666 / 23.9 | element 6 |
| 11 | -4.055 | 0.05 | air |  |
| 12 | -2.965 | 0.14 | 1.785896 / 44.2 | element 7 |
| 13 | 3.65 | d13 | air |  |
| 14 | 3.37 | 0.46 | 1.74013 / 49.2 | element 8, asphere |
| 15 | -48.641 | 0.34 | air |  |
| 16 | infinity | 0.46 | air | stop |
| 17 | 7.898 | 0.14 | 1.84666 / 23.9 | element 9 |
| 18 | 2.35 | 0.65 | 1.51633 / 64.1 | element 10 |
| 19 | -5.433 | d19 | air |  |
| 20 | 3.4 | 0.63 | 1.696797 / 55.5 | element 11 |
| 21 | -2.112 | 0.14 | 1.834 / 37.2 | element 12 |
| 22 | -9.719 | d22 | air |  |
| 23 | infinity | 0.65 | 1.51633 / 64.1 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | -3.46987 | 4.52418E-03 | -1.16451E-03 | 4.19744E-03 | -5.48293E-03 | 2.10828E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical example 1 in text.md |
| f_2 | focal length | position 2 | 7.18 | mm | 0.0287 | printed | Numerical example 1 in text.md |
| f_3 | focal length | position 3 | 15.81 | mm | 0.0632 | printed | Numerical example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to a focal length of 1 at the wide-angle end. Its spaces have two decimals, so
  the longest focal length is off by up to 0.5 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
