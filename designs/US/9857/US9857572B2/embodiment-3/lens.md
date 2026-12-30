# Projection lens, 6 elements, 16.458 mm, f/1.4

- lens: US9857572B2/embodiment-3
- source: US9857572B2
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.458
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Calin Technology from the patent "Fixed-focus projection lens". It has 6
elements with 4 aspheric surfaces. The focal length is 16.458 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 18.95.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.0124 | 3.705238 | 1.52516 / 56.281538 | asphere |
| 2 | 13.20766 | 27.59851 | air | asphere |
| 3 | 35.02584 | 4.400845 | 1.834 / 37.160494 |  |
| 4 | -166.657 | 11.62094 | air |  |
| 5 | infinity | 9.265208 | air | stop |
| 6 | -20.794 | 4.128043 | 1.784723 / 25.68344 |  |
| 7 | 24.2859 | 6.783116 | 1.622992 / 58.165770 |  |
| 8 | -58.0064 | 0.143169 | air |  |
| 9 | 52.40851 | 5.711219 | 1.772499 / 49.598366 |  |
| 10 | -41.6739 | 0.377883 | air |  |
| 11 | -1196.02 | 6.212418 | 1.52512 / 56.281538 | asphere |
| 12 | -29.278 | 10.58329 | air | asphere |
| 13 | infinity | 24.72 | 1.5168 / 64.16734 | plane plate |
| 14 | infinity | 0.1 | air |  |
| 15 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.33E-06 | -4.04E-08 | 1.93E-10 | -4.81E-13 | 5.11E-16 |
| 2 | -0.36042 | -1.4E-05 | -1.58E-07 | 3.71E-10 | -1.55E-12 | -1.84E-15 |
| 11 | 0 | -3.36E-05 | -4.45E-08 | -3.34E-10 | 1.5E-12 | -5.55E-15 |
| 12 | 0.352917 | -7.26E-06 | -3.02E-08 | -1.96E-10 | 7.23E-13 | -2.34E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.458 | mm | 0.165 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the table prints 18.95 mm as half of the effective aperture of the image source.
- Traced at full aperture for an object at infinity, the image is sharpest about 0.17 mm in front of
  the printed place, over the whole field.
- The table prints the index of surface 7 as 1.662992. This is a misprint for 1.622992: the Abbe
  number 58.17 belongs to that glass, the printed focal length of this lens (28.274 mm) needs it,
  and with it the printed focal length of the whole lens comes out and the lens is sharp.
- The table also has the conic constant -0.36042 of surface 2 in the column of apertures and lacks
  the leading digits of the glass of surface 9 (772499 / 598366); they are 1.772499 / 49.598366, as
  in the other embodiments.
- The table was read by an AI from the text of the patent and traced before it was taken.
