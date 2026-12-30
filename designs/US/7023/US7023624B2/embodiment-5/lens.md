# Zoom lens, 12 elements, 1 to 9.57 mm, f/1.85 to 2.01

- lens: US7023624B2/embodiment-5
- source: US7023624B2
- example: Numerical embodiment 5 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.57
- f_number: 1.85 to 2.01
- half_field_deg: 30.3 to 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and imaging apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 1 to 9.57 mm at f/1.85 to
2.01, with a half field of 30.3 to 3.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.3 | 0.14 | 3.29 | 0.89 | 0.6340035 |
| 2 | 4.29 | not given | not given | 2.57 | 0.86 | 0.42 | 1.112104 |
| 3 | 9.57 | 2.01 | 3.5 | 3.26 | 0.18 | 1.23 | 0.2876212 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.61 | 0.24 | 1.84666 / 23.9 | element 1 |
| 2 | 4.621 | 1.16 | 1.603112 / 60.6 | element 2 |
| 3 | -30.097 | 0.04 | air |  |
| 4 | 4.011 | 0.71 | 1.772499 / 49.6 | element 3 |
| 5 | 11.86 | d5 | air |  |
| 6 | 11.701 | 0.14 | 1.882997 / 40.8 | element 4 |
| 7 | 1.172 | 0.61 | air |  |
| 8 | -2.18 | 0.14 | 1.518229 / 58.9 | element 5 |
| 9 | 1.644 | 0.44 | 1.84666 / 23.9 | element 6 |
| 10 | 12.783 | d10 | air |  |
| 11 | 1.548 | 0.48 | 1.583126 / 59.4 | element 7, asphere |
| 12 | 8.572 | 0.24 | air |  |
| 13 | infinity | 0.05 | air | stop |
| 14 | 2.237 | 0.14 | 1.84666 / 23.9 | element 8 |
| 15 | 1.409 | 0.72 | air |  |
| 16 | 3.602 | 0.53 | 1.583126 / 59.4 | element 9, asphere |
| 17 | -4.741 | 0.14 | 1.805181 / 25.4 | element 10 |
| 18 | -8.206 | 0.24 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 2.627 | 0.76 | 1.696797 / 55.5 | element 11 |
| 21 | -1.906 | 0.12 | 1.84666 / 23.9 | element 12 |
| 22 | -6.931 | 0.48 | air |  |
| 23 | infinity | 0.54 | 1.51633 / 64.1 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 11 | -1.23771 | 1.41333E-03 | 1.867E-02 | -2.59136E-02 | 5.09119E-02 | 6.93038E-03 | -5.58759E-02 | 2.56279E-02 |
| 16 | 0.540518 | 0 | -8.77131E-03 | 0 | 7.51739E-03 | 0 | -9.19106E-03 | 3.79417E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.009 | printed | Numerical embodiment 5 in text.md |
| f_2 | focal length | position 2 | 4.29 | mm | 0.009 | printed | Numerical embodiment 5 in text.md |
| f_3 | focal length | position 3 | 9.57 | mm | 0.009 | printed | Numerical embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is printed for a focal length of 1 at the wide-angle end, and the spaces are rounded to
  0.01. Therefore the calculated focal lengths differ from the printed ones by up to 0.8 %.
- The last group moves for focusing on the fixed image plane; the patent prints only one value for
  the space behind it (D23, D21 or D22). Therefore the image distance of the table here changes with
  the position.
- The table was read by an AI from the text of the patent and traced before it was taken.
