# Zoom lens, 12 elements, 28.85 to 101 mm, f/3.3 to 9

- lens: US5691851A/example-12
- source: US5691851A
- example: Example 12 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.85 to 101
- f_number: 3.3 to 9
- half_field_deg: 36.85 to 12.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 2 aspheric
surfaces. The focal length is 28.85 to 101 mm at f/3.3 to 9, with a half field of 36.85 to 12.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d10 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.85 | 3.3 | 36.85 | 1.23 | 8.73 | 0.79 | 10.75 | 7.295475 |
| 2 | 53.98 | not given | not given | 2.21 | 4.75 | 4.84 | 4.72 | 25.87453 |
| 3 | 101 | 9 | 12.1 | 5.15 | 0.81 | 8.26 | 0.85 | 55.33447 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 424.11 | 2.4 | 1.51633 / 64.2 | element 1 |
| 2 | -60.06 | d2 | air |  |
| 3 | -38.54 | 1.2 | 1.804 / 46.6 | element 2 |
| 4 | 19.56 | 1.35 | air |  |
| 5 | 21.49 | 2.9 | 1.84666 / 23.8 | element 3 |
| 6 | 176.01 | d6 | air |  |
| 7 | 15.65 | 0.9 | 1.84666 / 23.8 | element 4 |
| 8 | 11.27 | 4.5 | 1.48749 / 70.2 | element 5 |
| 9 | -21.44 | 0.9 | 1.84666 / 23.8 | element 6 |
| 10 | -29.88 | d10 | air |  |
| 11 | infinity | 3 | air | stop |
| 12 | -24.67 | 2.55 | 1.80518 / 25.4 | element 7, asphere |
| 13 | -47.29 | 0.5 | air |  |
| 14 | -36.54 | 1 | 1.6516 / 58.5 | element 8 |
| 15 | 155.75 | 5.8 | 1.7725 / 49.6 | element 9 |
| 16 | -14.23 | d16 | air | asphere |
| 17 | -28.76 | 2.3 | 1.84666 / 23.8 | element 10 |
| 18 | -20.2 | 0.3 | air |  |
| 19 | -25.76 | 1.3 | 1.6968 / 55.5 | element 11 |
| 20 | -80.69 | 3.51 | air |  |
| 21 | -18.83 | 1.5 | 1.7725 / 49.6 | element 12 |
| 22 | 431.9 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 4.96 | -6.07E-05 | -3.6E-07 | -3.33E-09 |
| 16 | -2.66 | -1.12E-04 | 1.63E-07 | -1.37E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.85 | mm | 0.115 | printed | Example 12 in text.md |
| f_2 | focal length | position 2 | 53.98 | mm | 0.216 | printed | Example 12 in text.md |
| f_3 | focal length | position 3 | 101 | mm | 0.404 | printed | Example 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A6 and A8 of surface 12 are printed as +3.60 x 10^-7 and +3.33 x 10^-9. With both negative the
  light meets ten times better at both ends of the zoom range; the same lens in the patent
  US6236517B1 (example 3) has both negative. So these are used.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0075 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
