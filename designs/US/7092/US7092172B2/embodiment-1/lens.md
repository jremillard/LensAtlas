# Miniature camera lens, 4 elements, 4.6 mm, f/3.5

- lens: US7092172B2/embodiment-1
- source: US7092172B2
- example: Numerical Data 1 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.6
- f_number: 3.5
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Olympus for a small digital camera or a phone, 4.6 mm at f/3.5 for a 1/3 inch sensor. Four
single elements, all faces aspheric: positive, stop, negative, positive, positive. All elements are
plastic.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.33 | 0.98 | 1.5091 / 56.2 | element 1, asphere |
| 2 | 3.3 | 0.12 | air | asphere |
| 3 | infinity | 0.53 | air | stop |
| 4 | -0.9 | 0.5 | 1.5839 / 30.2 | element 2, asphere |
| 5 | -1.23 | 0.05 | air | asphere |
| 6 | -10.36 | 0.98 | 1.5091 / 56.2 | element 3, asphere |
| 7 | -4.45 | 0.05 | air | asphere |
| 8 | 500 | 2.64 | 1.5091 / 56.2 | element 4, asphere |
| 9 | -9.84 | 0.6 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.075798 | 6.8323E-03 | 7.0011E-03 | 0 | 0 |
| 2 | 16.269 | -4.4165E-02 | -5.1535E-02 | -1.3163E-01 | -4.6932E-03 |
| 4 | -0.78922 | -1.0535E-01 | -4.6823E-03 | 4.6585E-02 | -9.9136E-01 |
| 5 | -1.4014 | -5.839E-04 | 1.8702E-02 | 0 | 0 |
| 6 | 16.053 | 1.3798E-04 | -2.5576E-02 | 1.6382E-02 | -3.1037E-03 |
| 7 | -4.9016 | -3.04E-02 | 1.7725E-03 | 0 | 0 |
| 8 | -3.5486e+19 | 1.2022E-02 | -7.0126E-04 | 0 | 0 |
| 9 | -593180000 | 3.3798E-03 | -7.3468E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.6 | mm | 0.04 | printed | Numerical Data 1 in text.md |
| bf | paraxial focus from the last surface |  | 0.6 | mm | 0.035 | printed | Numerical Data 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 8 and 9 have very large negative conic constants (-3.5 x 10^19 and -5.9 x 10^8). The
  radius counts only at the very center; everywhere else these faces are flat apart from the A4 and
  A6 terms. The numbers are as printed. Some ray tracers stop at such a surface.
- The image height is 3 mm.
- The focal length is printed with one decimal.
- The table was read by an AI from the text of the patent and traced before it was taken.
