# Zoom lens, 9 elements, 30.88 to 30.9 mm, f/1.85

- lens: US6603610B2/embodiment-3
- source: US6603610B2
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.88 to 30.9
- f_number: 1.85
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax Corporation from the patent "Wide-angle lens system". It has 9 elements and 1
aspheric surface. The focal length is 30.88 to 30.9 mm at f/1.85, with a half field of 35.5 degrees.
The table gives 3 positions.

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

| position | focal length | magnification | object distance | F-number | half field (deg) | d8 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 30.9 | not given | infinity | 1.85 | 35.5 | 6.69 | 37.33 |
| 2 | 30.897 | -0.02 | 1536.11 | 1.85 | not given | 6.49 | 37.95 |
| 3 | 30.88 | -0.149 | 199.24 | 1.85 | not given | 5.16 | 41.94 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.996 | 5.35 | 1.72916 / 54.7 | element 1 |
| 2 | 1151.913 | 0.15 | air |  |
| 3 | 249.758 | 1.67 | 1.64769 / 33.8 | element 2 |
| 4 | 24.275 | 4.19 | air |  |
| 5 | 72.171 | 1.2 | 1.618 / 63.4 | element 3 |
| 6 | 21.571 | 8.8 | air |  |
| 7 | 35.383 | 5 | 1.801 / 35 | element 4 |
| 8 | -241.619 | d8 | air |  |
| 9 | -52.258 | 1.7 | 1.53172 / 48.9 | element 5 |
| 10 | 18.699 | 8.56 | 1.804 / 46.6 | element 6 |
| 11 | -57.906 | 0.7 | air |  |
| 12 | infinity | 6.64 | air | stop |
| 13 | -20.551 | 1.5 | 1.84666 / 23.8 | element 7 |
| 14 | 54.517 | 4.16 | 1.7275 / 40.3 | element 8 |
| 15 | -44.919 | 0.1 | air | asphere |
| 16 | -302.291 | 4.36 | 1.7725 / 49.6 | element 9 |
| 17 | -23.318 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | 2.06E-05 | 3.649E-08 | -5.445E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.9 | mm | 0.124 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.33 | mm | 0.1854 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial image distance from the last surface | position 2 | 37.95 | mm | 0.1853849777 | printed | Embodiment 3 in text.md |
| bf_3 | paraxial image distance from the last surface | position 3 | 41.94 | mm | 0.1852786642 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 8 is printed as -214.619 and taken as -241.619 (two
  digits exchanged). The focal length, the back focus and the two printed magnifications then
  follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
