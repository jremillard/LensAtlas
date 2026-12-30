# Zoom lens, 14 elements, 29.01 to 131 mm, f/2.87 to 8.2

- lens: US5691851A/example-50
- source: US5691851A
- example: Example 50 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.01 to 131
- f_number: 2.87 to 8.2
- half_field_deg: 36.7 to 9.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and 1 aspheric
surface. The focal length is 29.01 to 131 mm at f/2.87 to 8.2, with a half field of 36.7 to 9.4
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

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d18 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.01 | 2.87 | 36.7 | 10.5 | 2 | 3.48 | 13.93 | 6.787092 |
| 2 | 62.36 | not given | not given | 5.38 | 8.53 | 2.75 | 6.13 | 29.97176 |
| 3 | 131 | 8.2 | 9.4 | 1.98 | 15.23 | 1.01 | 1.03 | 71.03483 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -84.87 | 1.3 | 1.69679 / 55.5 | element 1 |
| 2 | 25.87 | 1.2 | air |  |
| 3 | 41.75 | 2.2 | 1.80518 / 25.4 | element 2 |
| 4 | 76.84 | d4 | air |  |
| 5 | 43.26 | 1 | 1.84665 / 23.8 | element 3 |
| 6 | 24.61 | 3.6 | 1.48749 / 70.2 | element 4 |
| 7 | -105.99 | 0.12 | air |  |
| 8 | 24.83 | 4.5 | 1.48749 / 70.2 | element 5 |
| 9 | -42.42 | d9 | air |  |
| 10 | -19.62 | 0.8 | 1.69679 / 55.5 | element 6 |
| 11 | 20.71 | 2.5 | 1.84665 / 23.8 | element 7 |
| 12 | -520.66 | d12 | air |  |
| 13 | infinity | 1.1 | air | stop |
| 14 | 51.22 | 2.6 | 1.48749 / 70.2 | element 8 |
| 15 | -32.83 | 0.15 | air | asphere |
| 16 | 136.53 | 0.8 | 1.84665 / 23.8 | element 9 |
| 17 | 17.86 | 4 | 1.58312 / 59.4 | element 10 |
| 18 | -23.72 | d18 | air |  |
| 19 | -327.69 | 2.8 | 1.84665 / 23.8 | element 11 |
| 20 | -36.41 | 0.3 | air |  |
| 21 | -54.64 | 1.2 | 1.80609 / 41 | element 12 |
| 22 | 75.63 | 3.8 | air |  |
| 23 | -22.99 | 1.3 | 1.77249 / 49.6 | element 13 |
| 24 | 54.69 | 2.1 | 1.84665 / 23.8 | element 14 |
| 25 | 160.01 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | -8.849 | 1.929E-06 | 3.133E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.01 | mm | 0.116 | printed | Example 50 in text.md |
| f_2 | focal length | position 2 | 62.36 | mm | 0.249 | printed | Example 50 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | Example 50 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two aspheric numbers of surface 15 are not as printed: K is printed as -8.849E-01 and A4 as
  -1.929E-05. With K = -8.849 and A4 = +1.929E-06 the light meets fifty times better at both ends of
  the zoom range (0.2 instead of 11 thousandths of the focal length), so these are used.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.029 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
