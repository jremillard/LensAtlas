# Zoom lens with a lens pair in front that corrects camera shake, 6 elements, 35.9 to 76.8 mm

- lens: US5387999A/embodiment-1
- source: US5387999A
- example: Table 1, first embodiment and taking lens in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 35.9 to 76.8
- f_number: 3.62 to 7.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Camera shake compensating optical system". It has
6 elements and 4 aspheric surfaces. The focal length is 35.9 to 76.8 mm at f/3.62 to 7.75. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 35.9 | 3.62 | 5.5 | 13 | 9.538086 |
| 2 | 76.8 | 7.75 | 14.65 | 3.85 | 48.60606 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1892.2 | 1.5 | 1.6968 / 56.5 | element 1 |
| 2 | 40.5 | 0.5 | air |  |
| 3 | 40 | 2.5 | 1.6968 / 56.5 | element 2 |
| 4 | infinity | d4 | air |  |
| 5 | 23.106 | 2.3 | 1.5834 / 31 | element 3, asphere |
| 6 | 12.604 | 4.568 | air | asphere |
| 7 | 39.982 | 4.13 | 1.51728 / 69.4 | element 4 |
| 8 | -12.342 | d8 | air | asphere |
| 9 | -42.406 | 3.68 | 1.493 / 57.8 | element 5, asphere |
| 10 | -24.822 | 4.825 | air |  |
| 11 | -10.68 | 1 | 1.6968 / 56.5 | element 6 |
| 12 | -49.657 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -0.02345 | -3.35E-04 | -6.04E-06 | 1.12E-07 | 5.68E-09 | -7.51E-10 | -1.47E-11 | -2.18E-12 | -2.63E-13 | -2.91E-14 |
| 6 | 0.11027 | -3E-04 | -5.41E-06 | 6.41E-07 | 8.35E-08 | 6.27E-09 | -2.04E-11 | -2.56E-12 | -2.9E-13 | -3.09E-14 |
| 8 | 0.29649 | 3.46E-05 | -2.5E-07 | 8.78E-08 | 1.72E-08 | 1.6E-09 | 2.92E-12 | -7.05E-13 | -1.51E-13 | -2.1E-14 |
| 9 | -0.02522 | 8.16E-05 | -6E-06 | 5.87E-07 | 4.42E-08 | -1.84E-09 | -3.51E-11 | -1.56E-12 | 1.98E-13 | 5.94E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9 | mm | 0.144 | printed | Table 1, first embodiment and taking lens in text.md |
| f_2 | focal length | position 2 | 76.8 | mm | 0.307 | printed | Table 1, first embodiment and taking lens in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 4 are the lens pair that corrects camera shake; surface 3 and 4 move sideways by 1
  mm for 1 degree. It is shown centered.
- The focal lengths 35.9 and 76.8 come from table 13; the heading of table 1 rounds them to 35 and
  77.
- The text says that the stop lies between the first and the second unit of the taking lens
  (surfaces 8 and 9) and that the table omits it.
- The formula uses epsilon = 1 for a sphere. The conic constant is epsilon - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
