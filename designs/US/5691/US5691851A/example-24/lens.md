# Zoom lens, 13 elements, 29.11 to 101.99 mm, f/4.3 to 9

- lens: US5691851A/example-24
- source: US5691851A
- example: Example 24 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.11 to 101.99
- f_number: 4.3 to 9
- half_field_deg: 36.6 to 11.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements and 4 aspheric
surfaces. The focal length is 29.11 to 101.99 mm at f/4.3 to 9, with a half field of 36.6 to 11.95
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

| position | focal length | F-number | half field (deg) | d5 | d9 | d15 | d17 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.11 | 4.3 | 36.6 | 9.33 | 0.8 | 2.47 | 7.08 | 6.191984 |
| 2 | 54.49 | not given | not given | 5.66 | 5.05 | 1.7 | 2.85 | 22.52117 |
| 3 | 101.99 | 9 | 11.95 | 0.9 | 8.28 | 1 | 0.75 | 49.35131 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.83 | 3.2 | 1.51633 / 64.2 | element 1 |
| 2 | -53.56 | 0.61 | air |  |
| 3 | -35.06 | 1.2 | 1.804 / 46.6 | element 2 |
| 4 | 17.05 | 3.28 | 1.84665 / 23.8 | element 3 |
| 5 | 74.99 | d5 | air |  |
| 6 | 15.96 | 1 | 1.84665 / 23.8 | element 4 |
| 7 | 11.49 | 4.3 | 1.48749 / 70.2 | element 5 |
| 8 | -19.95 | 1 | 1.84665 / 23.8 | element 6 |
| 9 | -27.33 | d9 | air |  |
| 10 | infinity | 3.5 | air | stop, asphere |
| 11 | -24.67 | 2.3 | 1.80518 / 25.4 | element 7, asphere |
| 12 | -46.17 | 0.19 | air |  |
| 13 | -34.22 | 1.2 | 1.65159 / 58.5 | element 8 |
| 14 | 356.16 | 5.5 | 1.74319 / 49.3 | element 9, asphere |
| 15 | -13.76 | d15 | air | asphere |
| 16 | -19.38 | 2.5 | 1.51633 / 64.2 | element 10 |
| 17 | -15.27 | d17 | air |  |
| 18 | -31.26 | 2.3 | 1.84665 / 23.8 | element 11 |
| 19 | -20.72 | 0.71 | air |  |
| 20 | -24 | 1.3 | 1.69679 / 55.5 | element 12 |
| 21 | 837.91 | 3.73 | air |  |
| 22 | -21.23 | 1.5 | 1.77249 / 49.6 | element 13 |
| 23 | 171.78 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 4.6 | -1.07E-04 | -8.17E-07 | -1.35E-08 |
| 11 | 4.71 | -8.41E-05 | -1.4E-07 | -8.96E-09 |
| 14 | 1.27 | 1.56E-05 | 1.44E-07 | 1.18E-09 |
| 15 | -2.63 | -1.15E-04 | 2.26E-07 | -1.31E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.11 | mm | 0.116 | printed | Example 24 in text.md |
| f_2 | focal length | position 2 | 54.49 | mm | 0.218 | printed | Example 24 in text.md |
| f_3 | focal length | position 3 | 101.99 | mm | 0.408 | printed | Example 24 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant of surface 11 is printed as -4.71. With +4.71 the light meets twenty times
  better at both ends of the zoom range, so that is used.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0081 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
