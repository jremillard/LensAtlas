# Miniature camera lens, 4 elements, 4.5 mm, f/3.2

- lens: US7092172B2/embodiment-3
- source: US7092172B2
- example: Numerical Data 3 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- f_number: 3.2
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Olympus for a small digital camera or a phone, 4.5 mm at f/3.2 for a 1/3 inch sensor. Four
single elements, all faces aspheric: positive, stop, negative, positive, positive. The text says
that the first and third are glass.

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
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.63 | 0.97 | 1.6779 / 55.3 | element 1, asphere |
| 2 | 2.86 | 0.2 | air | asphere |
| 3 | infinity | 0.52 | air | stop |
| 4 | -1.05 | 0.5 | 1.5839 / 30.2 | element 2, asphere |
| 5 | -1.26 | 0.1 | air | asphere |
| 6 | -19.08 | 1.09 | 1.5091 / 56.2 | element 3, asphere |
| 7 | -6.5 | 0.1 | air | asphere |
| 8 | 300 | 1.91 | 1.5091 / 56.2 | element 4, asphere |
| 9 | -20.64 | 0.79 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.18093 | 4.5318E-03 | 4.1201E-03 | 0 |
| 2 | 3.9847 | 9.5441E-04 | -2.8751E-02 | 0 |
| 4 | -0.44472 | -7.1775E-02 | 7.104E-02 | -1.6964E-01 |
| 5 | -0.74056 | 1.0694E-02 | 4.1614E-02 | 0 |
| 6 | 22.912 | 1.3407E-02 | -1.4085E-03 | 0 |
| 7 | 3.1891 | -1.7929E-02 | 2.3492E-03 | 0 |
| 8 | -3.5486e+19 | 1.5087E-03 | -1.4407E-04 | 0 |
| 9 | -593180000 | -1.0964E-03 | -6.6442E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.04 | printed | Numerical Data 3 in text.md |
| bf | paraxial focus from the last surface |  | 0.79 | mm | 0.035 | printed | Numerical Data 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 8 and 9 have very large negative conic constants (-3.5 x 10^19 and -5.9 x 10^8). The
  radius counts only at the very center; everywhere else these faces are flat apart from the A4 and
  A6 terms. The numbers are as printed. Some ray tracers stop at such a surface.
- The image height is 3 mm.
- The focal length is printed with one decimal.
- The table was read by an AI from the text of the patent and traced before it was taken.
