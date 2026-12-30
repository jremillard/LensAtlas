# Zoom lens, 9 elements, 1 to 9.5 mm, f/1.6 to 2.6

- lens: US5638216A/example-26
- source: US5638216A
- example: Example 26 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.5
- f_number: 1.6 to 2.6
- half_field_deg: 29.55 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 to 9.5 mm at f/1.6 to 2.6, with a half field of 29.55 to 3.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 29.55 | 0.16 | 3.42 | 1.25 | 0.5972717 |
| 2 | 3.2 | not given | not given | 2.16 | 1.42 | 0.49 | 1.360913 |
| 3 | 9.5 | 2.6 | 3.4 | 3.34 | 0.25 | 1.25 | 0.5857034 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.0009 | 0.177 | 1.80518 / 25.4 | element 1 |
| 2 | 3.8488 | 0.8142 | 1.60311 / 60.7 | element 2 |
| 3 | 197.4586 | 0.0354 | air |  |
| 4 | 3.4593 | 0.4956 | 1.6935 / 53.2 | element 3 |
| 5 | 8.4416 | d5 | air |  |
| 6 | 6.2214 | 0.0885 | 1.883 / 40.8 | element 4 |
| 7 | 0.9967 | 0.462 | air |  |
| 8 | -2.2273 | 0.0885 | 1.6968 / 55.5 | element 5 |
| 9 | 6.1217 | 0.1947 | air |  |
| 10 | 2.9634 | 0.3009 | 1.84666 / 23.8 | element 6 |
| 11 | 57.0023 | d11 | air |  |
| 12 | infinity | 0.1947 | air | stop |
| 13 | 2.6139 | 0.5841 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -6.5823 | d14 | air |  |
| 15 | 3.0013 | 0.0885 | 1.84666 / 23.8 | element 8 |
| 16 | 1.3629 | 0.0757 | air |  |
| 17 | 1.5854 | 0.7257 | 1.58313 / 59.4 | element 9 |
| 18 | -3.3155 | 1.1504 | air | asphere |
| 19 | infinity | 0.9381 | 1.51633 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 2.3198 | -3.3984E-02 | -3.7102E-03 | -3.8384E-03 | -7.7012E-04 |
| 18 | 0.26967 | -5.8794E-03 | -1.6763E-03 | -1.2876E-02 | 8.7071E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 26 in text.md |
| f_2 | focal length | position 2 | 3.2 | mm | 0.0128 | printed | Example 26 in text.md |
| f_3 | focal length | position 3 | 9.5 | mm | 0.038 | printed | Example 26 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Another reading of the misprint of surface 18 is as sharp: K = 2.6967 as printed and A4 = +5.8794
  x 10^-3 instead of minus, which is close to examples 15 and 24. The rays cannot tell which one is
  right.
- The conic constant of surface 18 is printed as 2.6967 without a power of ten. With 2.6967 x 10^-1
  the light meets thirteen times better, so that is used.
- The lens is given for a shortest focal length of 1 mm. Real sizes follow by multiplying all
  lengths.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.00095 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
