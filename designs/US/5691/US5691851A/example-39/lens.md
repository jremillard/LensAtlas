# Zoom lens, 10 elements, 28.79 to 101.62 mm, f/4.33 to 9.06

- lens: US5691851A/example-39
- source: US5691851A
- example: Example 39 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.79 to 101.62
- f_number: 4.33 to 9.06
- half_field_deg: 36.9 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 3 aspheric
surfaces. The focal length is 28.79 to 101.62 mm at f/4.33 to 9.06, with a half field of 36.9 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d13 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.79 | 4.33 | 36.9 | 9.5 | 3.14 | 2.89 | 7.8 | 5.989184 |
| 2 | 54.09 | not given | not given | 7.39 | 5.68 | 4.94 | 1.85 | 27.22054 |
| 3 | 101.62 | 9.06 | 12 | 1.23 | 7.07 | 6.92 | 1.05 | 56.3991 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.92 | 2.4 | 1.84665 / 23.8 | element 1 |
| 2 | 696.28 | 1.2 | air |  |
| 3 | -47.73 | 1.2 | 1.6779 / 54.9 | element 2 |
| 4 | 20.89 | d4 | air | asphere |
| 5 | 15.63 | 1.8 | 1.80609 / 41 | element 3 |
| 6 | 17.84 | 3.5 | 1.58913 / 61.2 | element 4 |
| 7 | -18.1 | 1 | 1.84665 / 23.8 | element 5 |
| 8 | -35.34 | d8 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | -19.57 | 1.2 | 1.80518 / 25.4 | element 6, asphere |
| 11 | -116.9 | d11 | air |  |
| 12 | 176.03 | 4.9 | 1.73077 / 40.6 | element 7 |
| 13 | -14.46 | d13 | air | asphere |
| 14 | -74.45 | 1.2 | 1.77249 / 49.6 | element 8 |
| 15 | 45.43 | 2.53 | air |  |
| 16 | 58.77 | 2.5 | 1.69894 / 30.1 | element 9 |
| 17 | 215.43 | 3.6 | air |  |
| 18 | -30.22 | 1.5 | 1.74319 / 49.3 | element 10 |
| 19 | 698.7 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0.4532 | -1.965E-05 | 6.603E-09 | -6.817E-10 |
| 10 | 4.209 | -5.143E-05 | 2.654E-08 | -8.482E-09 |
| 13 | -2.834 | -8.895E-05 | 2.645E-07 | -6.889E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.79 | mm | 0.115 | printed | Example 39 in text.md |
| f_2 | focal length | position 2 | 54.09 | mm | 0.216 | printed | Example 39 in text.md |
| f_3 | focal length | position 3 | 101.62 | mm | 0.406 | printed | Example 39 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 10 is printed as -9.80, which gives no picture at all. The radius -19.57 is
  calculated from the focal lengths; it gives all three within 0.2 % (example 40, almost the same
  lens, has -19.62). Its true value may differ by about 0.5 %.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.017 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
