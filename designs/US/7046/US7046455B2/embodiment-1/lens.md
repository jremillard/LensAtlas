# Zoom lens, 3 elements, 39 to 77.5 mm, f/6.1 to 12.1

- lens: US7046455B2/embodiment-1
- source: US7046455B2
- example: Numerical data 1 in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 77.5
- f_number: 6.1 to 12.1
- half_field_deg: 28.4 to 15.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Variable magnification lens and imaging
apparatus using the same". It has 3 elements and 2 aspheric surfaces. The focal length is 39 to 77.5
mm at f/6.1 to 12.1, with a half field of 28.4 to 15.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d7 |
|---|---|---|---|---|---|
| 1 | 39 | 6.1 | 28.4 | 18.578 | 11.96 |
| 2 | 55 | not given | not given | 13.259 | 28.367 |
| 3 | 77.5 | 12.1 | 15.6 | 9.491 | 51.446 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.5 | 2 | 1.58423 / 30.49 | element 1, asphere |
| 2 | -21.5 | 3.67 | air | asphere |
| 3 | 32.13 | 7.53 | 1.51633 / 64.14 | element 2 |
| 4 | -17.15 | 0.8 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -13.14 | 1.45 | 1.51633 / 64.14 | element 3 |
| 7 | -225.29 | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.4614 | -6.9742E-05 | 2.1868E-06 | 7.1915E-09 | -1.1036E-10 | -7.7769E-12 |
| 2 | 1.3337 | 3.7265E-06 | 2.3055E-06 | 1.1588E-08 | -1.2266E-09 | 2.3436E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Numerical data 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.96 | mm | 0.3 | printed | Numerical data 1 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Numerical data 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 28.367 | mm | 0.3 | printed | Numerical data 1 in text.md |
| f_3 | focal length | position 3 | 77.5 | mm | 0.31 | printed | Numerical data 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 51.446 | mm | 0.3 | printed | Numerical data 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
