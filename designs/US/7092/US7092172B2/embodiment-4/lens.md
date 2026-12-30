# Miniature camera lens, 4 elements, 4.9 mm, f/2.4

- lens: US7092172B2/embodiment-4
- source: US7092172B2
- example: Numerical Data 4 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.9
- f_number: 2.4
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Olympus for a small digital camera or a phone, 4.9 mm at f/2.4 for a 1/3 inch sensor. Four
single elements, all faces aspheric: positive, stop, negative, positive, positive. The first and
third are glass, the others are plastic.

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
- Half field: 31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.82 | 1.22 | 1.5831 / 59.4 | element 1, asphere |
| 2 | 4.06 | 0.23 | air | asphere |
| 3 | infinity | 0.4 | air | stop |
| 4 | -2.28 | 0.5 | 1.5839 / 30.2 | element 2, asphere |
| 5 | -7.13 | 0.11 | air | asphere |
| 6 | -7.16 | 0.87 | 1.8061 / 40.9 | element 3, asphere |
| 7 | -2.79 | 0.1 | air | asphere |
| 8 | 300 | 1.5 | 1.5091 / 56.2 | element 4, asphere |
| 9 | -247.18 | 1.73 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.35885 | -1.1794E-03 | 5.3463E-04 | 0 |
| 2 | 5.2264 | 1.1141E-02 | 1.0771E-03 | 0 |
| 4 | -2.0296 | -3.0425E-02 | -8.3232E-03 | -3.768E-02 |
| 5 | -41.823 | 4.7941E-02 | -1.54E-02 | 0 |
| 6 | 19.967 | 2.7582E-02 | -1.7023E-04 | 0 |
| 7 | -6.1217 | -2.7227E-02 | 6.7906E-03 | 0 |
| 8 | -3.5486e+19 | 3.5355E-03 | -1.1022E-04 | 0 |
| 9 | -593180000 | -6.7287E-03 | -7.6835E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.9 | mm | 0.04 | printed | Numerical Data 4 in text.md |
| bf | paraxial focus from the last surface |  | 1.73 | mm | 0.035 | printed | Numerical Data 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 8 and 9 have very large negative conic constants (-3.5 x 10^19 and -5.9 x 10^8). The
  radius counts only at the very center; everywhere else these faces are flat apart from the A4 and
  A6 terms. The numbers are as printed. Some ray tracers stop at such a surface.
- The image height is 3 mm.
- The focal length is printed with one decimal.
- The table was read by an AI from the text of the patent and traced before it was taken.
