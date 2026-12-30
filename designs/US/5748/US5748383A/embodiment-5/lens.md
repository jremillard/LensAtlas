# Zoom lens, 13 elements, 30.9169 to 147.7946 mm, f/4.02 to 11

- lens: US5748383A/embodiment-5
- source: US5748383A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.9169 to 147.7946
- f_number: 4.02 to 11
- half_field_deg: 35.8 to 8.07
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 13
elements and 1 aspheric surface. The focal length is 30.9169 to 147.7946 mm at f/4.02 to 11, with a
half field of 35.8 to 8.07 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d10 | d13 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 30.9169 | 4.02 | 35.8 | 0.8482 | 5.4134 | 2.4631 | 17.6574 | 7.1756 |
| 2 | 60.1178 | 6.4 | 18.97 | 10.3647 | 3.6051 | 4.2714 | 9.7281 | 26.377 |
| 3 | 147.7946 | 11 | 8.07 | 25.4903 | 1.8177 | 6.0588 | 1.8177 | 68.0529 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.0994 | 5.0894 | 1.48749 / 70.45 | element 1 |
| 2 | -44.119 | 1.3329 | 1.84666 / 23.83 | element 2 |
| 3 | -76.0097 | d3 | air |  |
| 4 | 27.3639 | 0.9694 | 1.6968 / 55.48 | element 3, asphere |
| 5 | 10.437 | 3.6353 | air |  |
| 6 | -68.4246 | 0.9694 | 1.835 / 42.97 | element 4 |
| 7 | 38.4023 | 0.3635 | air |  |
| 8 | 14.8954 | 3.8776 | 1.71736 / 29.5 | element 5 |
| 9 | -26.0186 | 0.9694 | 1.835 / 42.97 | element 6 |
| 10 | 65.3204 | d10 | air |  |
| 11 | -9337.4469 | 2.06 | 1.5168 / 64.2 | element 7 |
| 12 | -19.2331 | 2.1812 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -17.1666 | 3.0294 | 1.48749 / 70.45 | element 8 |
| 15 | -8.001 | 0.9694 | 1.84666 / 23.83 | element 9 |
| 16 | -12.7488 | 0.1212 | air |  |
| 17 | 80.0472 | 2.4235 | 1.48749 / 70.45 | element 10 |
| 18 | -21.8595 | d18 | air |  |
| 19 | -197.0321 | 2.9803 | 1.84666 / 23.83 | element 11 |
| 20 | -28.2805 | 1.7494 | air |  |
| 21 | -42.5548 | 1.2118 | 1.835 / 42.97 | element 12 |
| 22 | 340.6548 | 4.3603 | air |  |
| 23 | -16.2846 | 1.4541 | 1.8042 / 46.51 | element 13 |
| 24 | -297.6284 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0.9548 | -6.18887E-05 | -1.54322E-07 | -2.57961E-09 | 1.43098E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.9169 | mm | 0.124 | printed | Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.1756 | mm | 0.1855014 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 60.1178 | mm | 0.24 | printed | Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.377 | mm | 0.3607068 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 147.7946 | mm | 0.591 | printed | Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 68.0529 | mm | 0.8867676 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the thickness behind surface 5 as "36353". Taken as 3.6353: with it all printed
  focal lengths and back focus values follow within 0.05 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
