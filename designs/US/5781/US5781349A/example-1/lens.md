# Projection lens, 14 elements, 157.87 to 192.6 mm, f/4 to 4.5

- lens: US5781349A/example-1
- source: US5781349A
- example: Example 1 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 157.87 to 192.6
- f_number: 4 to 4.5
- half_field_deg: 27.6 to 23.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and 2
aspheric surfaces. The focal length is 157.87 to 192.6 mm at f/4 to 4.5, with a half field of 27.6
to 23.2 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d29 | d30 |
|---|---|---|---|---|---|---|
| 1 | 157.87 | 4 | 27.6 | 57.95 | 0 | 352.9891 |
| 2 | 175.23 | not given | not given | 46.31 | 27.84 | 353.0031 |
| 3 | 192.6 | 4.5 | 23.2 | 36.77 | 55.69 | 353.0053 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.89 | 7.2 | 1.62299 / 58.2 | element 1 |
| 2 | 79.13 | 13.38 | air |  |
| 3 | 135.13 | 15.05 | 1.51633 / 64.2 | element 2 |
| 4 | 1080.05 | 9.99 | air |  |
| 5 | 137.45 | 6 | 1.60311 / 60.7 | element 3, asphere |
| 6 | 60.03 | 47.47 | air |  |
| 7 | 274.48 | 3.7 | 1.60311 / 60.7 | element 4 |
| 8 | 135.78 | 15.06 | air |  |
| 9 | -79.45 | 3.5 | 1.7725 / 49.6 | element 5 |
| 10 | -464.61 | 0.53 | air |  |
| 11 | 393.54 | 8.25 | 1.6727 / 32.1 | element 6 |
| 12 | -131.56 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 236.75 | 11 | 1.51823 / 59 | element 7 |
| 15 | -236.75 | 10.15 | air |  |
| 16 | -90.46 | 4.4 | 1.7859 / 44.2 | element 8 |
| 17 | -131.01 | 18.81 | air |  |
| 18 | 256.5 | 15.05 | 1.51823 / 59 | element 9 |
| 19 | -148.42 | 29.47 | air |  |
| 20 | -175.61 | 5.7 | 1.7725 / 49.6 | element 10 |
| 21 | 175.61 | 2.75 | air |  |
| 22 | 170.6 | 12.65 | 1.497 / 81.6 | element 11 |
| 23 | -257.52 | 0.2 | air |  |
| 24 | -911.49 | 4.7 | 1.834 / 37.2 | element 12 |
| 25 | 236.68 | 1.48 | air |  |
| 26 | 356.29 | 9.75 | 1.497 / 81.6 | element 13 |
| 27 | -258.75 | 0.2 | air |  |
| 28 | 478.09 | 13 | 1.48749 / 70.2 | element 14 |
| 29 | -150 | d29 | air | asphere |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 2.685 | 1.253E-07 | 1.606E-12 | 2.028E-15 | 7.11E-19 | 6.075E-23 |
| 29 | -0.7655 | 4.285E-08 | -5.103E-12 | 4.415E-15 | -8.951E-19 | 2.351E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 157.87 | mm | 0.631 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 175.23 | mm | 0.701 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 192.6 | mm | 0.77 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the surfaces from the screen. The table is for a screen at infinity. The last
  surface is a fixed stop; the space in front of it changes in zooming and the image keeps its
  distance from it.
- The patent text prints radius 4 as 1030.05. With 1080.05, one digit changed, the three focal
  lengths follow to 0.02 % and the image stays 353.0 mm behind surface 30, the fixed stop, at all
  positions, and the printed condition values -f1/fw = 0.681, f2/fw = 1.092 and bfw/fw = 2.236
  follow. With 1030.05 they are 0.679, 1.092 and 2.240.
- The table was read by an AI from the text of the patent and traced before it was taken.
