# Zoom lens, 11 elements, 1 to 9.58 mm, f/1.85 to 2.03

- lens: US7023624B2/embodiment-2
- source: US7023624B2
- example: Numerical embodiment 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.58
- f_number: 1.85 to 2.03
- half_field_deg: 30.3 to 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and imaging apparatus having
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 1 to 9.58 mm at f/1.85 to
2.03, with a half field of 30.3 to 3.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d18 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.3 | 0.14 | 3.29 | 0.89 | 0.561672 |
| 2 | 4.44 | not given | not given | 2.57 | 0.87 | 0.39 | 1.064926 |
| 3 | 9.58 | 2.03 | 3.5 | 3.25 | 0.19 | 1.16 | 0.2890514 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.866 | 0.24 | 1.84666 / 23.9 | element 1 |
| 2 | 4.636 | 1.17 | 1.603112 / 60.6 | element 2 |
| 3 | -27.295 | 0.04 | air |  |
| 4 | 3.969 | 0.71 | 1.772499 / 49.6 | element 3 |
| 5 | 11.415 | d5 | air |  |
| 6 | 10.82 | 0.14 | 1.834807 / 42.7 | element 4 |
| 7 | 1.124 | 0.64 | air |  |
| 8 | -2.163 | 0.14 | 1.513225 / 55.6 | element 5 |
| 9 | 1.58 | 0.44 | 1.84666 / 23.9 | element 6 |
| 10 | 8.871 | d10 | air |  |
| 11 | 1.567 | 0.48 | 1.583126 / 59.4 | element 7, asphere |
| 12 | 12.737 | 0.24 | air |  |
| 13 | infinity | 0.19 | air | stop |
| 14 | 2.351 | 0.14 | 1.84666 / 23.9 | element 8 |
| 15 | 1.419 | 0.48 | air |  |
| 16 | 3.449 | 0.37 | 1.48749 / 70.2 | element 9, asphere |
| 17 | -11.512 | 0.24 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | 2.383 | 0.81 | 1.696797 / 55.5 | element 10 |
| 20 | -1.835 | 0.12 | 1.84666 / 23.9 | element 11 |
| 21 | -6.931 | 0.58 | air |  |
| 22 | infinity | 0.54 | 1.51633 / 64.1 | plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 11 | -0.972348 | 1.41335E-03 | 9.11649E-03 | -2.59143E-02 | 4.42239E-02 | 6.93066E-03 | -4.64573E-02 | 2.0439E-02 |
| 16 | -0.0820862 | 0 | -9.88884E-03 | 0 | 1.51432E-02 | 0 | -1.76805E-02 | 7.29444E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.009 | printed | Numerical embodiment 2 in text.md |
| f_2 | focal length | position 2 | 4.44 | mm | 0.009 | printed | Numerical embodiment 2 in text.md |
| f_3 | focal length | position 3 | 9.58 | mm | 0.009 | printed | Numerical embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is printed for a focal length of 1 at the wide-angle end, and the spaces are rounded to
  0.01. Therefore the calculated focal lengths differ from the printed ones by up to 0.8 %.
- The last group moves for focusing on the fixed image plane; the patent prints only one value for
  the space behind it (D23, D21 or D22). Therefore the image distance of the table here changes with
  the position.
- The table was read by an AI from the text of the patent and traced before it was taken.
