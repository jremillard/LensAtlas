# Small camera lens, 4 elements, 4.3 mm, f/4

- lens: US7009784B2/embodiment-1
- source: US7009784B2
- example: Numerical data 1
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: 4.0
- half_field_deg: 35.0
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens of four elements for digital cameras and mobile phones. The stop lies between the first
and the second one. By Olympus, from the patent "Imaging optical system and electronic apparatus
using the same".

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -271.81 | 0.66 | 1.5256 / 56.4 | asphere |
| 2 | -5.1 | 0.05 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 3.28 | 0.61 | 1.5256 / 56.4 | asphere |
| 5 | -9.12 | 0.99 | air | asphere |
| 6 | -0.57 | 0.5 | 1.5839 / 30.2 | asphere |
| 7 | -1.09 | 0.05 | air | asphere |
| 8 | 2.17 | 2 | 1.5256 / 56.4 | asphere |
| 9 | 236.09 | 1.55 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -272100 | -6.7464E-02 | 1.1364E-02 |
| 2 | 2.33 | -6.1688E-03 | 5.7802E-03 |
| 4 | 6.1445 | 4.6994E-02 | -2.0949E-02 |
| 5 | 0 | -1.8079E-02 | -4.4733E-02 |
| 6 | -0.8496 | 3.1949E-01 | -1.2238E-01 |
| 7 | -0.84248 | 7.3059E-02 | 2.5423E-02 |
| 8 | -11.014 | -1.4291E-03 | 0 |
| 9 | -0 | 1.1536E-03 | -4.1752E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.0172 | printed | text before numerical data 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image height is printed too: 3 mm.
- **Misprint corrected:** r6 is printed as 0.57. With it the focal length is 0.89 mm; with -0.57,
  like the negative r6 of the other embodiments, it is 4.24.
- **Misprint corrected:** K of surface 1 is printed as -2.7210 x 10^-5. Used here: x 10^5, as
  printed in the third embodiment.
- **Misprint corrected:** K of surface 8 is printed as -1.1014 x 10^-1. Used here: -1.1014 x 10, as
  in the second and third embodiments. As printed, the rays of the edge of the field do not get
  through.
- **Misprint corrected:** A4 of surface 2 is printed as -6.1688 x 10^-2 here and as -6.1688 x 10^-3
  in the second embodiment. The two powers of ten are changed over: so both lenses are sharp to
  about 0.01 mm over the field, as printed neither is.
- The focal length calculated from the table is 4.24, 1.4 % below the printed 4.30. The radii have
  only two or three digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
