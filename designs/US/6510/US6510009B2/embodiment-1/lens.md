# Wide-angle zoom lens for a compact camera, 7 elements, 28.8 to 77.7 mm, f/5.7 to 10.5

- lens: US6510009B2/embodiment-1
- source: US6510009B2
- example: Numerical data 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 77.7
- f_number: 5.7 to 10.5
- half_field_deg: 38.1 to 15.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for a compact 35 mm film camera, with a positive group in front and a
negative one behind. 7 elements, 1 aspheric surface. The first element is hollow on both sides,
which gives a field of more than 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 28.8 | 5.7 | 38.1 | 13.27193 | 7.2297 |
| 2 | 45.4 | 8.3 | 26.1 | 6.91897 | 25.0261 |
| 3 | 77.7 | 10.5 | 15.7 | 2.33952 | 59.6578 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.933 | 1.3099 | 1.78590 / 44.20 | element 1 |
| 2 | 27.9037 | 0.6858 | air |  |
| 3 | 30.8202 | 2.3 | 1.52542 / 55.78 | element 2 |
| 4 | 46.3413 | 1.2565 | air | asphere |
| 5 | 79.2844 | 2.837 | 1.48749 / 70.23 | element 3 |
| 6 | -18.8393 | 0.5 | air |  |
| 7 | 61.2786 | 7.6434 | 1.48749 / 70.23 | element 4 |
| 8 | -12.499 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -250.5495 | 3.5567 | 1.48749 / 70.23 | element 5 |
| 11 | -18.4622 | 0.3 | air |  |
| 12 | -39.0092 | 1.3 | 1.71999 / 50.22 | element 6 |
| 13 | 999.9476 | 4.7475 | air |  |
| 14 | -12 | 1.8 | 1.69680 / 55.53 | element 7 |
| 15 | -95.2658 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.9056E-04 | 8.5539E-07 | 1.018E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.1152 | printed | lens table of Numerical data 1 in text.md |
| f_2 | focal length | position 2 | 45.4 | mm | 0.1816 | printed | lens table of Numerical data 1 in text.md |
| f_3 | focal length | position 3 | 77.7 | mm | 0.3108 | printed | lens table of Numerical data 1 in text.md |
| bf_1 | back focal distance | position 1 | 7.22966 | mm | 0.02 | printed | lens table of Numerical data 1 in text.md |
| bf_2 | back focal distance | position 2 | 25.02605 | mm | 0.025 | printed | lens table of Numerical data 1 in text.md |
| bf_3 | back focal distance | position 3 | 59.65779 | mm | 0.06 | printed | lens table of Numerical data 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 7.2844 for the radius of surface 5. A digit is lost: it is 79.2844. Then all
  focal lengths and image distances agree with the printed ones to three or four digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
