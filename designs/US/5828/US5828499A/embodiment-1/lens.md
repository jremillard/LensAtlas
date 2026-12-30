# Zoom lens, 13 elements, 35.9994 to 171.2472 mm, f/3.44 to 10

- lens: US5828499A/embodiment-1
- source: US5828499A
- example: First Embodiment in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.9994 to 171.2472
- f_number: 3.44 to 10
- half_field_deg: 31.275 to 7.005
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 13 elements and 1
aspheric surface. The focal length is 35.9994 to 171.2472 mm at f/3.44 to 10, with a half field of
31.275 to 7.005 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.9994 | 3.44 | 31.275 | 2.125 | 5.5759 | 1.9251 | 17.223 | 7.5 |
| 2 | 74.9995 | 5.92 | 15.545 | 12.2703 | 4.4709 | 3.0301 | 7.6584 | 32.4216 |
| 3 | 171.2472 | 10 | 7.005 | 23.5222 | 1.25 | 6.251 | 1.8688 | 74.6205 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.4581 | 4 | 1.48749 / 70.41 | element 1 |
| 2 | -36.9722 | 1.375 | 1.86074 / 23.01 | element 2 |
| 3 | -56.7475 | d3 | air |  |
| 4 | -33.5253 | 1.125 | 1.8155 / 44.54 | element 3 |
| 5 | 24.1962 | 1.25 | air |  |
| 6 | 20.7363 | 3.125 | 1.80458 / 25.5 | element 4 |
| 7 | -58.5771 | 0.625 | air |  |
| 8 | -26.7377 | 1.125 | 1.8155 / 44.54 | element 5 |
| 9 | 110.9249 | d9 | air |  |
| 10 | 85.8044 | 2.125 | 1.5168 / 64.1 | element 6 |
| 11 | -24.8231 | d11 | air |  |
| 12 | infinity | 2.25 | air | stop |
| 13 | -42.035 | 1.25 | 1.58518 / 30.24 | element 7, asphere |
| 14 | -62.4264 | 0.375 | air |  |
| 15 | 32.707 | 3.375 | 1.48749 / 70.41 | element 8 |
| 16 | -13.7978 | 1.25 | 1.86074 / 23.01 | element 9 |
| 17 | -22.0324 | 1.75 | air |  |
| 18 | -25 | 1.625 | 1.49108 / 57.57 | element 10 |
| 19 | -20.8237 | d19 | air |  |
| 20 | -95.9566 | 3.125 | 1.80458 / 25.5 | element 11 |
| 21 | -23.7547 | 0.125 | air |  |
| 22 | -45.4547 | 1.25 | 1.8042 / 46.51 | element 12 |
| 23 | -291.6725 | 4.625 | air |  |
| 24 | -15.3382 | 1.5 | 1.8155 / 44.54 | element 13 |
| 25 | -614.1443 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -2.059E-05 | 1.3875E-08 | -1.0571E-09 | -4.308E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9994 | mm | 0.144 | printed | First Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.5 | mm | 0.2159964 | printed | First Embodiment in text.md |
| f_2 | focal length | position 2 | 74.9995 | mm | 0.3 | printed | First Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 32.4216 | mm | 0.449997 | printed | First Embodiment in text.md |
| f_3 | focal length | position 3 | 171.2472 | mm | 0.685 | printed | First Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 74.6205 | mm | 1.0274832 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two exponents of the asphere are printed as 10^5 and 10^8. Used here: 10^-5 and 10^-8, as in the
  other embodiments.
- The table was read by an AI from the text of the patent and traced before it was taken.
