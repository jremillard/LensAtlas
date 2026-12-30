# Miniature camera lens, 4 elements, 4.7 mm, f/2.8

- lens: US7092172B2/embodiment-2
- source: US7092172B2
- example: Numerical Data 2 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: 2.8
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Olympus for a small digital camera or a phone, 4.7 mm at f/2.8 for a 1/3 inch sensor. Four
single elements, all faces aspheric: positive, stop, negative, positive, positive. The first is
glass, the others are plastic.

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
| 1 | 1.78 | 1.01 | 1.6779 / 55.3 | element 1, asphere |
| 2 | 3.57 | 0.21 | air | asphere |
| 3 | infinity | 0.43 | air | stop |
| 4 | -1.72 | 0.5 | 1.5839 / 30.2 | element 2, asphere |
| 5 | -2.24 | 0.1 | air | asphere |
| 6 | -4.4 | 0.78 | 1.5091 / 56.2 | element 3, asphere |
| 7 | -2.87 | 0.1 | air | asphere |
| 8 | 300 | 1.63 | 1.5091 / 56.2 | element 4, asphere |
| 9 | -84.94 | 1.38 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.20971 | 2.3654E-03 | 3.1037E-03 | 0 |
| 2 | 4.878 | 3.2966E-03 | -1.5751E-02 | 0 |
| 4 | -1.4015 | -3.6868E-02 | -5.6464E-03 | -6.7915E-02 |
| 5 | -2.4168 | 3.7716E-02 | -1.2219E-02 | 0 |
| 6 | 10.107 | 3.0421E-02 | -9.2829E-03 | 0 |
| 7 | -2.5874 | -1.6234E-02 | 2.9518E-03 | 0 |
| 8 | -3.5486e+19 | 4.6389E-04 | -1.55E-05 | 0 |
| 9 | -593180000 | -4.9294E-03 | -1.4313E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.04 | printed | Numerical Data 2 in text.md |
| bf | paraxial focus from the last surface |  | 1.38 | mm | 0.035 | printed | Numerical Data 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 8 and 9 have very large negative conic constants (-3.5 x 10^19 and -5.9 x 10^8). The
  radius counts only at the very center; everywhere else these faces are flat apart from the A4 and
  A6 terms. The numbers are as printed. Some ray tracers stop at such a surface.
- The image height is 3 mm.
- The focal length is printed with one decimal.
- The table was read by an AI from the text of the patent and traced before it was taken.
