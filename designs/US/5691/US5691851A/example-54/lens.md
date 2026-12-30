# Zoom lens, 10 elements, 28.7 to 101.14 mm, f/3.5 to 9

- lens: US5691851A/example-54
- source: US5691851A
- example: Example 54 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 101.14
- f_number: 3.5 to 9
- half_field_deg: 37 to 12.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 3 aspheric
surfaces. The focal length is 28.7 to 101.14 mm at f/3.5 to 9, with a half field of 37 to 12.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d9 | d12 | d15 | d18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.7 | 3.5 | 37 | 1.32 | 10.84 | 1.84 | 2.57 | 12.92 | 8.371243 |
| 2 | 53.87 | not given | not given | 1.6 | 7.5 | 5.07 | 5.19 | 4.81 | 31.77973 |
| 3 | 101.14 | 9 | 12.05 | 3.5 | 0.79 | 6.75 | 6.95 | 0.81 | 68.15227 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -474.441 | 2.3 | 1.51633 / 64.2 | element 1 |
| 2 | -86.318 | d2 | air |  |
| 3 | -53.852 | 1.3 | 1.48749 / 70.2 | element 2 |
| 4 | 20.545 | 0.43 | air |  |
| 5 | 19.938 | 2.2 | 1.84666 / 23.3 | element 3 |
| 6 | 28.569 | d6 | air |  |
| 7 | 13.552 | 0.9 | 1.84666 / 23.8 | element 4 |
| 8 | 11.028 | 3.4 | 1.48749 / 70.2 | element 5 |
| 9 | -54.664 | d9 | air |  |
| 10 | infinity | 1.3 | air | stop |
| 11 | -19.884 | 3.34 | 1.80518 / 25.4 | element 6, asphere |
| 12 | -99.255 | d12 | air |  |
| 13 | -535.2 | 1.1 | 1.84666 / 23.8 | element 7 |
| 14 | 56.062 | 4.8 | 1.8044 / 39.6 | element 8 |
| 15 | -15.486 | d15 | air | asphere |
| 16 | -20.343 | 1.5 | 1.6779 / 54.9 | element 9, asphere |
| 17 | 41.355 | 2.4 | 1.84666 / 23.8 | element 10 |
| 18 | 81.462 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 4.37101 | -1.10863E-06 | -2.79493E-09 | 9.80348E-09 |
| 15 | -2.61082 | -6.0047E-05 | 1.9863E-07 | -9.07033E-10 |
| 16 | 0.903869 | 2.939E-05 | 6.78396E-08 | 3.91359E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | Example 54 in text.md |
| f_2 | focal length | position 2 | 53.87 | mm | 0.215 | printed | Example 54 in text.md |
| f_3 | focal length | position 3 | 101.14 | mm | 0.405 | printed | Example 54 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A4 of surface 11 is printed as -1.10863 x 10^-5. With 10^-6 the light meets sixteen times better
  at the long end and three times better at the short end, so that is used.
- The radius of surface 9 is printed as "-5664". With -54.664, where "4." was lost, all three focal
  lengths follow within 0.11 %.
- A6 of surface 16 is printed as 6.78396 x 10^-6; the lens is much sharper with a smaller term.
  10^-8 is used, as in the sister examples.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0074 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
