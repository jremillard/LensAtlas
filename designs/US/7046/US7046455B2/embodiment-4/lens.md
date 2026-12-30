# Zoom lens, 4 elements, 39 to 77.4 mm, f/6.1 to 12

- lens: US7046455B2/embodiment-4
- source: US7046455B2
- example: Numerical data 4 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 77.4
- f_number: 6.1 to 12
- half_field_deg: 28.4 to 15.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Variable magnification lens and imaging
apparatus using the same". It has 4 elements and 1 aspheric surface. The focal length is 39 to 77.4
mm at f/6.1 to 12, with a half field of 28.4 to 15.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d9 |
|---|---|---|---|---|---|
| 1 | 39 | 6.1 | 28.4 | 17.145 | 13.036 |
| 2 | 55 | not given | not given | 12.164 | 29.55 |
| 3 | 77.4 | 12 | 15.6 | 8.648 | 52.661 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.805 | 1.7 | 1.64769 / 33.79 | element 1 |
| 2 | -32.936 | 0.9 | air |  |
| 3 | 13.168 | 2 | 1.49241 / 57.66 | element 2 |
| 4 | 13.226 | 2.39 | air | asphere |
| 5 | 22.99 | 5.15 | 1.51633 / 64.14 | element 3 |
| 6 | -15.997 | 0.8 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -13.5739 | 1.5 | 1.51633 / 64.14 | element 4 |
| 9 | infinity | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 1.2955 | 1.1282E-06 | 2.7204E-06 | -2.8869E-07 | 8.2762E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Numerical data 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 13.036 | mm | 0.3 | printed | Numerical data 4 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Numerical data 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.55 | mm | 0.3 | printed | Numerical data 4 in text.md |
| f_3 | focal length | position 3 | 77.4 | mm | 0.31 | printed | Numerical data 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 52.661 | mm | 0.3 | printed | Numerical data 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
