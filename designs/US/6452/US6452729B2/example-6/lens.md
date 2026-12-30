# Zoom lens for a digital camera, 10 elements, 4.45 to 12.7 mm, f/2.89 to 2.88

- lens: US6452729B2/example-6
- source: US6452729B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.45 to 12.7
- f_number: 2.89 to 2.88
- half_field_deg: 38.35 to 14.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta for a digital camera. 10 elements, 5 aspheric surfaces. A negative front
group, then groups that move in front of a small image sensor with a cover plate.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.45 | 2.89 | 38.35 | 12.38 | 1.1 | 1.105 | 1.1998 |
| 2 | 7.8 | 2.86 | 23.45 | 4.928 | 1.15 | 5.106 | 1.1999 |
| 3 | 12.7 | 2.88 | 14.7 | 0.8 | 1.695 | 10.03 | 1.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.526 | 1.2 | 1.85000 / 40.04 | element 1 |
| 2 | 5.077 | 3.231 | air |  |
| 3 | -21.07 | 0.8 | 1.5220 / 52.20 | element 2, asphere |
| 4 | 10.927 | 1.982 | air | asphere |
| 5 | 15.886 | 1.5 | 1.84666 / 23.82 | element 3 |
| 6 | 174.288 | d6 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 9.287 | 2.306 | 1.7545 / 51.57 | element 4 |
| 9 | -349.383 | 0.1 | air |  |
| 10 | 6.64 | 2.719 | 1.6510 / 55.78 | element 5 |
| 11 | -23.819 | 0.01 | 1.5140 / 42.83 | element 6 |
| 12 | -23.819 | 0.7 | 1.84666 / 23.82 | element 7 |
| 13 | 7.513 | 1.067 | air |  |
| 14 | 77.556 | 1.5 | 1.5834 / 30.23 | element 8, asphere |
| 15 | -28.791 | d15 | air | asphere |
| 16 | -13.077 | 1 | 1.84666 / 23.82 | element 9 |
| 17 | -59.445 | d17 | air | asphere |
| 18 | 14.286 | 1.8 | 1.7433 / 49.22 | element 10 |
| 19 | -39.143 | 0.7 | air |  |
| 20 | infinity | 2 | 1.51680 / 64.20 | filter or cover plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.1002E-03 | -4.9358E-05 | 1.2351E-06 |
| 4 | 0 | 5.9048E-04 | -5.4586E-05 | 9.6499E-07 |
| 14 | 0 | 8.0102E-04 | 1.5056E-04 | -6.979E-06 |
| 15 | 0 | 3.2385E-03 | 2.2838E-04 | 3.5975E-06 |
| 17 | 0 | -2.08E-04 | 2.0642E-06 | 1.6655E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.45 | mm | 0.0178 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 7.8 | mm | 0.0312 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 12.7 | mm | 0.0508 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints A4 of surface 4 as "0.59048 x -3". It is 0.59048E-3.
- The patent prints 59.445 for the radius of surface 17. The minus sign is lost: with -59.445 the
  three printed focal lengths follow and the image stays in one place, 1.2 mm behind the plate as in
  all other examples.
- The patent prints 0.49358E-4 for A6 of surface 3. The minus sign is lost: with it oblique points
  are sharp at all three positions, as printed they are not. The other examples have a negative
  value there.
- The patent does not print the distance of the image. The last thickness is calculated: 1.200,
  1.200, 1.200 mm at the 3 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
