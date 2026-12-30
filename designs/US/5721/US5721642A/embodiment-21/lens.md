# Zoom lens, 9 elements, 23.803 to 49 mm, f/3.47 to 4.73

- lens: US5721642A/embodiment-21
- source: US5721642A
- example: Embodiment 21 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 23.803 to 49
- f_number: 3.47 to 4.73
- half_field_deg: 41.28 to 23.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 9 elements and 1 aspheric
surface. The focal length is 23.803 to 49 mm at f/3.47 to 4.73, with a half field of 41.28 to 23.8
degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | object distance | F-number | half field (deg) | d6 | d8 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 25.5 | infinity | 3.47 | 41.28 | 23.11846 | 7.95829 | 0.46783 | 39.73672 |
| 2 | 35 | infinity | 4.11 | 31.45 | 10.7069 | 9.59439 | 11.24329 | 39.73673 |
| 3 | 49 | infinity | 4.73 | 23.8 | 1.65476 | 3.5147 | 26.37513 | 39.73676 |
| 4 | 23.803 | 383.0145 | not given | not given | 26.1322 | 4.94455 | 0.46783 | 39.73672 |
| 5 | 32.371 | 383.0145 | not given | not given | 13.62221 | 6.67908 | 11.24329 | 39.73674 |
| 6 | 44.134 | 383.0145 | not given | not given | 4.65526 | 0.5142 | 26.37513 | 39.73677 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.6622 | 3 | 1.61272 / 58.5 | element 1 |
| 2 | 14.9036 | 5.9348 | air | asphere |
| 3 | 30.1296 | 2.3751 | 1.79668 / 45.4 | element 2 |
| 4 | 22.5872 | 4.5 | air |  |
| 5 | 22.4103 | 4 | 1.73038 / 25.5 | element 3 |
| 6 | 33.2972 | d6 | air |  |
| 7 | 143.1473 | 1.6 | 1.49782 / 82.5 | element 4 |
| 8 | -38.4004 | d8 | air |  |
| 9 | infinity | 0.5 | air | stop |
| 10 | 21.8482 | 5 | 1.56013 / 47 | element 5 |
| 11 | -55.8544 | 0.9429 | air |  |
| 12 | -28.8504 | 7.5429 | 1.68893 / 31.1 | element 6 |
| 13 | 26.3305 | 1.8333 | air |  |
| 14 | -46.0254 | 2.8452 | 1.59319 / 67.9 | element 7 |
| 15 | -18.8797 | 1.5 | air |  |
| 16 | -91.7202 | 2.13 | 1.49782 / 82.5 | element 8 |
| 17 | -36.7451 | d17 | air |  |
| 18 | 161.9599 | 2 | 1.5168 / 64.1 | element 9 |
| 19 | 432.1271 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.441 | 1.93E-07 | 3.18E-09 | -3E-12 | 8E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.5 | mm | 0.102 | printed | Embodiment 21 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Embodiment 21 in text.md |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | Embodiment 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the spaces prints the focal lengths 25.85 and 48.80, the head of the table 25.50 and
  49.00. The surfaces give 25.50 and 49.00.
- The near positions: the patent prints the distance from the object to the image plane. The object
  distance from surface 1 is calculated from it. The traced image then falls on the same plane as at
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
