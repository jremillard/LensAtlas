# Zoom lens, 14 elements, 19.682 to 34 mm, f/2.88

- lens: US5721642A/embodiment-1
- source: US5721642A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 8
- object: finite
- focal_length_mm: 19.682 to 34
- f_number: 2.88
- half_field_deg: 47.68 to 32.205
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 14 elements and 1 aspheric
surface. The focal length is 19.682 to 34 mm at f/2.88, with a half field of 47.68 to 32.205
degrees. The table gives 8 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | object distance | F-number | half field (deg) | d8 | d11 | d13 | d17 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 20.5 | infinity | 2.88 | 47.68 | 19.5351 | 3.53475 | 1.54528 | 9.73143 | 39.49158 |
| 2 | 24 | infinity | 2.88 | 42.1 | 12.68258 | 7.61249 | 4.0589 | 7.26988 | 42.21435 |
| 3 | 28 | infinity | 2.88 | 37.395 | 7.1514 | 9.6631 | 7.08276 | 4.61998 | 45.32104 |
| 4 | 34 | infinity | 2.88 | 32.205 | 1 | 9.97063 | 9.83202 | 2 | 51.03575 |
| 5 | 19.682 | 360.9497 | not given | not given | 22.07078 | 0.99907 | 1.54528 | 9.73143 | 39.49158 |
| 6 | 23.006 | 360.9496 | not given | not given | 15.2624 | 5.03267 | 4.0589 | 7.26988 | 42.21435 |
| 7 | 26.742 | 360.9495 | not given | not given | 9.79958 | 7.01491 | 7.08276 | 4.61998 | 45.32105 |
| 8 | 32.205 | 360.9494 | not given | not given | 3.76429 | 7.20634 | 9.83202 | 2 | 51.03575 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.8646 | 2.5 | 1.77279 / 49.5 | element 1, asphere |
| 2 | 19.0563 | 12.2538 | air |  |
| 3 | -89.7386 | 2 | 1.78797 / 47.5 | element 2 |
| 4 | 43.6226 | 3.0774 | air |  |
| 5 | -1278.677 | 2.7808 | 1.75692 / 31.6 | element 3 |
| 6 | -114.4184 | 0.2 | air |  |
| 7 | 37.2342 | 3.5 | 1.75692 / 31.6 | element 4 |
| 8 | 70.643 | d8 | air |  |
| 9 | 58.7658 | 1.2 | 1.71736 / 29.5 | element 5 |
| 10 | 27.8095 | 7.7426 | 1.5186 / 70 | element 6 |
| 11 | -62.9952 | d11 | air |  |
| 12 | 40.9312 | 2.9396 | 1.713 / 53.9 | element 7 |
| 13 | 178.2683 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | -40.2685 | 1.2 | 1.7481 / 52.3 | element 8 |
| 16 | 28.7416 | 3.3073 | 1.80518 / 25.4 | element 9 |
| 17 | 203.9851 | d17 | air |  |
| 18 | 59.1968 | 3.8 | 1.65844 / 50.8 | element 10 |
| 19 | -63.0449 | 1.5 | air |  |
| 20 | 79.5746 | 2 | 1.7847 / 26.1 | element 11 |
| 21 | 30.6815 | 1.8153 | air |  |
| 22 | 121.6247 | 3.3377 | 1.79668 / 45.4 | element 12 |
| 23 | -76.5204 | 0.2 | air |  |
| 24 | 275.3981 | 6.1577 | 1.6228 / 57 | element 13 |
| 25 | -21.9059 | 1.7 | 1.86074 / 23 | element 14 |
| 26 | -60.5026 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.9551E-06 | 7.4971E-09 | -1.2898E-11 | 2.0419E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.5 | mm | 0.082 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 28 | mm | 0.112 | printed | Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 34 | mm | 0.136 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric term C2 is printed as 0.0900. Used here: 0, as in all other embodiments. As printed
  the focal length would be -12 mm, with 0 it is 20.50 as printed. The last term is labeled C11; it
  is C10 of the formula.
- The near positions: the patent prints the distance from the object to the image plane. The object
  distance from surface 1 is calculated from it. The traced image then falls on the same plane as at
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
