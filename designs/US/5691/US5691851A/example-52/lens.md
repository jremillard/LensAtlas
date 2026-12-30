# Zoom lens, 10 elements, 28.86 to 101.62 mm, f/4 to 6.8

- lens: US5691851A/example-52
- source: US5691851A
- example: Example 52 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.86 to 101.62
- f_number: 4 to 6.8
- half_field_deg: 36.85 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 28.86 to 101.62 mm at f/4 to 6.8, with a half field of 36.85 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d7 | d10 | d13 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.86 | 4 | 36.85 | 1.55 | 10.9 | 1.59 | 2.96 | 12.65 | 7.105257 |
| 2 | 54.15 | not given | not given | 2.04 | 7.35 | 4.33 | 4.56 | 4.12 | 31.06707 |
| 3 | 101.62 | 6.8 | 12 | 2.83 | 0.8 | 6.76 | 6.36 | 0.78 | 64.37552 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.651 | 2.4 | 1.84666 / 23.8 | element 1 |
| 2 | -210.243 | d2 | air |  |
| 3 | -57.111 | 1.2 | 1.6968 / 55.5 | element 2 |
| 4 | 25.245 | d4 | air |  |
| 5 | 14.735 | 0.9 | 1.84666 / 23.8 | element 3 |
| 6 | 11.795 | 5.2 | 1.48749 / 70.2 | element 4 |
| 7 | -34.908 | d7 | air |  |
| 8 | infinity | 1.8 | air | stop |
| 9 | -20.722 | 1.2 | 1.80518 / 25.4 | element 5, asphere |
| 10 | -139.003 | d10 | air |  |
| 11 | -601.244 | 1.1 | 1.84666 / 23.8 | element 6 |
| 12 | 55.479 | 4.8 | 1.8044 / 39.6 | element 7 |
| 13 | -16.038 | d13 | air | asphere |
| 14 | -23.754 | 2.2 | 1.80518 / 25.4 | element 8 |
| 15 | -18.995 | 1.76 | air |  |
| 16 | -26.193 | 1.3 | 1.6968 / 55.5 | element 9 |
| 17 | -35.687 | 2.16 | air |  |
| 18 | -20.887 | 1.4 | 1.6968 / 55.5 | element 10 |
| 19 | 138.03 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 3.96689 | -1.84402E-05 | 5.52186E-08 | -1.27174E-09 |
| 13 | -2.97329 | -7.57432E-05 | 2.46583E-07 | -8.50518E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.86 | mm | 0.115 | printed | Example 52 in text.md |
| f_2 | focal length | position 2 | 54.15 | mm | 0.217 | printed | Example 52 in text.md |
| f_3 | focal length | position 3 | 101.62 | mm | 0.406 | printed | Example 52 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the ninth element is printed as "L69680" and of the tenth as 1.69580; both are
  1.69680, the glass with the printed Abbe number 55.5.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0067 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
