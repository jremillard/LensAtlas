# Zoom lens, 6 elements, 36.1674 to 68.4419 mm, f/3.8 to 7.2

- lens: US5479295A/embodiment-2
- source: US5479295A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.1674 to 68.4419
- f_number: 3.8 to 7.2
- half_field_deg: 30.3 to 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 6 elements and 1
aspheric surface. The focal length is 36.1674 to 68.4419 mm at f/3.8 to 7.2, with a half field of
30.3 to 17.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 36.1674 | 3.8 | 30.3 | 11.4632 | 9.9511 |
| 2 | 50.2326 | 5.3 | 23.1 | 6.2317 | 24.0162 |
| 3 | 68.4419 | 7.2 | 17.5 | 2.6525 | 42.2255 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.328 | 2.01 | 1.72 / 50.2 | element 1 |
| 2 | 28.2758 | 1.26 | air |  |
| 3 | -17.3823 | 2.26 | 1.744 / 45 | element 2 |
| 4 | 12.4571 | 5.02 | 1.5186 / 70 | element 3 |
| 5 | -18.9673 | 0.13 | air |  |
| 6 | 36.3213 | 2.64 | 1.53996 / 59.6 | element 4 |
| 7 | -20.1965 | 1.76 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -41.3167 | 3.14 | 1.81474 / 37 | element 5, asphere |
| 10 | -22.5665 | 3.89 | air |  |
| 11 | -10.9468 | 1.51 | 1.77279 / 49.5 | element 6 |
| 12 | -64.5325 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -3.675 | 2.55E-05 | 4.563E-07 | -4.071E-09 | 4.017E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1674 | mm | 0.145 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.9511 | mm | 0.2170044 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50.2326 | mm | 0.201 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 24.0162 | mm | 0.3013956 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 68.4419 | mm | 0.274 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 42.2255 | mm | 0.4106514 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the radius of surface 5 is -18.9673, the patent
  text has -18.6973. With this number the printed focal lengths and back focuses follow within 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
