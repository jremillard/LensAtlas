# Zoom lens, 9 elements, 1 to 3 mm, f/2.202 to 3.567

- lens: US6124984A/embodiment-7
- source: US6124984A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3
- f_number: 2.202 to 3.567
- half_field_deg: 31.165 to 10.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical zoom lens system".
It has 9 elements and 2 aspheric surfaces. The focal length is 1 to 3 mm at f/2.202 to 3.567, with a
half field of 31.165 to 10.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.202 | 31.165 | 2.97679 | 0.42852 | 0.38473 |
| 2 | 1.714 | 2.692 | 18.46 | 1.29485 | 1.20648 | 0.38476 |
| 3 | 3 | 3.567 | 10.45 | 0.28568 | 2.60679 | 0.38485 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1167 | 0.1857 | 1.86994 / 39.82 | element 1 |
| 2 | 1.3558 | 0.4262 | air |  |
| 3 | -7.0527 | 0.1571 | 1.48749 / 70.41 | element 2 |
| 4 | 2.185 | 0.0071 | air |  |
| 5 | 1.718 | 0.368 | 1.86074 / 23.01 | element 3 |
| 6 | 3.2356 | d6 | air |  |
| 7 | infinity | 0.1428 | air | stop |
| 8 | 1.5457 | 0.3405 | 1.86994 / 39.82 | element 4 |
| 9 | 23.9136 | 0.0071 | air |  |
| 10 | 1.0356 | 0.3416 | 1.49782 / 82.52 | element 5 |
| 11 | 2.6302 | 0.0607 | air |  |
| 12 | -49.2184 | 0.2256 | 1.86074 / 23.01 | element 6 |
| 13 | 0.8474 | 0.4891 | air |  |
| 14 | 1.5428 | 0.3456 | 1.79668 / 45.37 | element 7, asphere |
| 15 | 24.5336 | d15 | air |  |
| 16 | -22.6776 | 0.282 | 1.79668 / 45.37 | element 8 |
| 17 | -2.9258 | 0.1428 | air | asphere |
| 18 | infinity | 0.5471 | 1.5168 / 64.1 | element 9 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | -4.75934E-02 | -6.66061E-03 | 2.95222E-02 |
| 17 | 0 | 7.54543E-02 | -3.68093E-02 | 5.46038E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.38473 | mm | 0.006 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 1.714 | mm | 0.00686 | printed | Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.38476 | mm | 0.010284 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 3 | mm | 0.012 | printed | Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.38485 | mm | 0.018 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the zoom positions has its labels one line off: the line "f" holds the space behind
  surface 6, "d5" the space behind surface 15 and "d13" the back focus. The focal lengths come from
  the head of the table.
- The index of surface 16 is printed as 1.66547 beside the Abbe number 45.37. The glass of surface
  14 with this Abbe number has 1.79668, and only this value gives the printed focal lengths, back
  focus and f3/f2 = 2.00.
- The table was read by an AI from the text of the patent and traced before it was taken.
