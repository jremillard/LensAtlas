# Zoom lens, 13 elements, 29 to 100.99 mm, f/3.13 to 8.2

- lens: US5691851A/example-44
- source: US5691851A
- example: Example 44 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 100.99
- f_number: 3.13 to 8.2
- half_field_deg: 36.75 to 12.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements and 1 aspheric
surface. The focal length is 29 to 100.99 mm at f/3.13 to 8.2, with a half field of 36.75 to 12.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.13 | 36.75 | 9.5 | 1.8 | 3.21 | 10.43 | 7.904382 |
| 2 | 52.34 | not given | not given | 5.85 | 4.9 | 2.26 | 4.5 | 25.95096 |
| 3 | 100.99 | 8.2 | 12.1 | 0.86 | 8.02 | 0.63 | 1.09 | 57.59097 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -92.61 | 1.3 | 1.77249 / 49.6 | element 1 |
| 2 | 22.41 | 3.19 | air |  |
| 3 | 28.98 | 2.5 | 1.80518 / 25.4 | element 2 |
| 4 | 82.62 | d4 | air |  |
| 5 | 42.9 | 1 | 1.80518 / 25.4 | element 3 |
| 6 | 17.61 | 3.1 | 1.48749 / 70.2 | element 4 |
| 7 | -224.38 | 0.2 | air |  |
| 8 | 21.69 | 3 | 1.58312 / 59.4 | element 5 |
| 9 | -60.66 | d9 | air |  |
| 10 | -22.32 | 1 | 1.71999 / 50.3 | element 6 |
| 11 | 27.66 | 2.5 | 1.68893 / 31.1 | element 7 |
| 12 | -54.13 | d12 | air |  |
| 13 | infinity | 1.1 | air | stop |
| 14 | 308.85 | 1.8 | 1.80518 / 25.4 | element 8 |
| 15 | -50.98 | 0.12 | air | asphere |
| 16 | 91.64 | 1.1 | 1.84665 / 23.8 | element 9 |
| 17 | 20.47 | 3.9 | 1.48749 / 70.2 | element 10 |
| 18 | -19.97 | d18 | air |  |
| 19 | -69.49 | 2.2 | 1.84665 / 23.8 | element 11 |
| 20 | -33.75 | 2.27 | air |  |
| 21 | -43.23 | 1.5 | 1.77249 / 49.6 | element 12 |
| 22 | 473.67 | 4 | air |  |
| 23 | -16.98 | 1.5 | 1.77249 / 49.6 | element 13 |
| 24 | -248.23 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | -11.05 | 8.344E-06 | 3.774E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Example 44 in text.md |
| f_2 | focal length | position 2 | 52.34 | mm | 0.209 | printed | Example 44 in text.md |
| f_3 | focal length | position 3 | 100.99 | mm | 0.404 | printed | Example 44 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first value of d4 is printed as 9.30. The table of conditions gives -8.64 for its change to
  the long end, so 9.50 is right; the focal length then follows within 0.1 % (0.6 % before).
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0098 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
