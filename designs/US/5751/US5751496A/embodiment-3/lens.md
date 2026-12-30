# Zoom lens, embodiment 3

- lens: US5751496A/embodiment-3
- source: US5751496A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.99
- f_number: 1.85 to 2.98
- half_field_deg: 30.35 to 3.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and 2 aspheric surfaces. The focal length is 1 to 9.99 mm at f/1.85 to 2.98, with a half
field of 30.35 to 3.35 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.35 | 0.17 | 2.55 | 0.74 | 0.21 | 0.661102 |
| 2 | 3.3 | not given | not given | 1.66 | 1.07 | 0.39 | 0.57 | 0.6412198 |
| 3 | 9.99 | 2.98 | 3.35 | 2.53 | 0.2 | 0.74 | 0.21 | 0.6525328 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.0449 | 0.1707 | 1.84666 / 23.8 | element 1 |
| 2 | 3.1438 | 1.122 | 1.72 / 50.3 | element 2 |
| 3 | -19.298 | 0.0366 | air |  |
| 4 | 3.1937 | 0.561 | 1.834 / 37.2 | element 3 |
| 5 | 10.2575 | d5 | air |  |
| 6 | 5.1346 | 0.122 | 1.883 / 40.8 | element 4 |
| 7 | 0.9132 | 0.4777 | air |  |
| 8 | -1.1182 | 0.122 | 1.60311 / 60.7 | element 5 |
| 9 | 1.5516 | 0.3976 | 1.84666 / 23.8 | element 6 |
| 10 | -18.2409 | d10 | air |  |
| 11 | infinity | 0.2439 | air | stop |
| 12 | 1.20746 | 0.7976 | 1.6691 / 55.4 | element 7, asphere |
| 13 | -62.7628 | 0.0366 | air |  |
| 14 | 1.8033 | 0.122 | 1.92286 / 20.9 | element 8 |
| 15 | 1.024 | d15 | air |  |
| 16 | 1.52963 | 0.5 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -2.7922 | d17 | air |  |
| 18 | 10.6906 | 0.122 | 1.84666 / 23.8 | element 10 |
| 19 | 1.926 | 0.4268 | air |  |
| 20 | infinity | 0.8537 | 1.51633 / 64.2 | glass block |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 12 | -0.927818 | 7.05206E-03 | 1.36874E-03 |
| 16 | -0.542795 | -6.03199E-02 | -2.30104E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 3.3 | mm | 0.0132 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 9.99 | mm | 0.04 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide-angle end.
- The table prints the glass N7 beside R11, the stop. It belongs to R12, the first surface of the
  lens behind it; the focal lengths then come out as printed.
- The table prints C = 2.30104D-02 for R16. In the other examples C has a minus sign there, and with
  -0.0230104 the light at the wide-angle end meets within 0.004 instead of 0.2, so the minus sign is
  used.
- The table was read by an AI from the text of the patent and traced before it was taken.
