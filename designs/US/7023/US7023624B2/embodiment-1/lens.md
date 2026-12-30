# Zoom lens, 12 elements, 1 to 9.57 mm, f/1.85 to 2.12

- lens: US7023624B2/embodiment-1
- source: US7023624B2
- example: Numerical embodiment 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.57
- f_number: 1.85 to 2.12
- half_field_deg: 30.3 to 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and imaging apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 1 to 9.57 mm at f/1.85 to
2.12, with a half field of 30.3 to 3.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.3 | 0.14 | 3.39 | 0.99 | 0.4337046 |
| 2 | 4.46 | not given | not given | 2.64 | 0.89 | 0.4 | 1.019397 |
| 3 | 9.57 | 2.12 | 3.5 | 3.34 | 0.19 | 1.13 | 0.3069067 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.106 | 0.24 | 1.84666 / 23.9 | element 1 |
| 2 | 4.553 | 1.15 | 1.603112 / 60.6 | element 2 |
| 3 | -37.625 | 0.04 | air |  |
| 4 | 4.041 | 0.68 | 1.772499 / 49.6 | element 3 |
| 5 | 11.869 | d5 | air |  |
| 6 | 11.248 | 0.14 | 1.834807 / 42.7 | element 4 |
| 7 | 1.174 | 0.55 | air |  |
| 8 | -3.018 | 0.12 | 1.804 / 46.6 | element 5 |
| 9 | 5.244 | 0.18 | air |  |
| 10 | 3.052 | 0.48 | 1.84666 / 23.9 | element 6 |
| 11 | -3.775 | 0.12 | 1.834807 / 42.7 | element 7 |
| 12 | 17.868 | d12 | air |  |
| 13 | 1.668 | 0.48 | 1.6935 / 53.2 | element 8, asphere |
| 14 | 16.532 | 0.24 | air |  |
| 15 | infinity | 0.13 | air | stop |
| 16 | 2.764 | 0.14 | 1.84666 / 23.9 | element 9 |
| 17 | 1.391 | 0.48 | air |  |
| 18 | 3.46 | 0.36 | 1.48749 / 70.2 | element 10, asphere |
| 19 | -15.631 | 0.24 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 2.577 | 0.77 | 1.696797 / 55.5 | element 11 |
| 22 | -1.908 | 0.12 | 1.84666 / 23.9 | element 12 |
| 23 | -6.47 | 0.8 | air |  |
| 24 | infinity | 0.54 | 1.51633 / 64.1 | plate |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.692971 | -5.71811E-04 | 2.13071E-03 | -2.02829E-03 | 1.0935E-03 |
| 18 | -3.65825 | 2.47064E-03 | 1.54845E-02 | -2.49725E-02 | 1.28664E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.009 | printed | Numerical embodiment 1 in text.md |
| f_2 | focal length | position 2 | 4.46 | mm | 0.009 | printed | Numerical embodiment 1 in text.md |
| f_3 | focal length | position 3 | 9.57 | mm | 0.009 | printed | Numerical embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is printed for a focal length of 1 at the wide-angle end, and the spaces are rounded to
  0.01. Therefore the calculated focal lengths differ from the printed ones by up to 0.8 %.
- The last group moves for focusing on the fixed image plane; the patent prints only one value for
  the space behind it (D23, D21 or D22). Therefore the image distance of the table here changes with
  the position.
- The table was read by an AI from the text of the patent and traced before it was taken.
