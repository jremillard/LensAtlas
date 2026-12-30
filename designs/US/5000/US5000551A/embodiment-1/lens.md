# Zoom lens, 13 elements, 35.9981 to 103.0187 mm, f/3.6 to 4.6

- lens: US5000551A/embodiment-1
- source: US5000551A
- example: Table 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.9981 to 103.0187
- f_number: 3.6 to 4.6
- half_field_deg: 32.4 to 11.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 13 elements and 1 aspheric
surface. The focal length is 35.9981 to 103.0187 mm at f/3.6 to 4.6, with a half field of 32.4 to
11.4 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 35.9981 | 3.6 | 32.4 | 1.5844 | 14.6271 | 9.199 | 41.3233 |
| 2 | 59.9964 | not given | not given | 12.4303 | 8.5396 | 7.8301 | 51.1822 |
| 3 | 103.0187 | 4.6 | 11.4 | 23.1397 | 2.5286 | 7.4701 | 59.7216 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.278 | 1.5 | 1.86074 / 23 | element 1 |
| 2 | 58.806 | 7.3 | 1.5186 / 69.9 | element 2 |
| 3 | -124.613 | 0.1 | air |  |
| 4 | 33.356 | 3.8 | 1.6968 / 55.6 | element 3 |
| 5 | 52.494 | d5 | air |  |
| 6 | 75.327 | 1.5 | 1.6968 / 55.6 | element 4, asphere |
| 7 | 13.051 | 5.4 | air |  |
| 8 | -24.719 | 1.2 | 1.6968 / 55.6 | element 5 |
| 9 | 109.615 | 0.2 | air |  |
| 10 | 29.74 | 3.3 | 1.80458 / 25.5 | element 6 |
| 11 | -75.999 | 1.2 | 1.84042 / 43.3 | element 7 |
| 12 | 158.365 | d12 | air |  |
| 13 | 45.324 | 3.2 | 1.5168 / 64.1 | element 8 |
| 14 | -38.885 | 0.1 | air |  |
| 15 | 21.606 | 6.2 | 1.5186 / 69.9 | element 9 |
| 16 | -21.375 | 3 | 1.80454 / 39.6 | element 10 |
| 17 | 54.807 | d17 | air |  |
| 18 | 375.899 | 4.5 | 1.62041 / 60.1 | element 11 |
| 19 | -23.234 | 0.1 | air |  |
| 20 | 74.386 | 3.3 | 1.65844 / 50.8 | element 12 |
| 21 | -56.208 | 2.4 | air |  |
| 22 | -20.007 | 1.2 | 1.80454 / 39.6 | element 13 |
| 23 | -829.763 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -2.279E-06 | -8.209E-08 | 6.91E-10 | -2.805E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9981 | mm | 0.144 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 41.3233 | mm | 0.2159886 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 59.9964 | mm | 0.24 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 51.1822 | mm | 0.3599784 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 103.0187 | mm | 0.412 | printed | Table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 59.7216 | mm | 0.6181122 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the iris is between the second and the third lens group. The space there
  changes with zooming and the place is not printed; surface 13, the front of the third group, is
  taken.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.017 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
