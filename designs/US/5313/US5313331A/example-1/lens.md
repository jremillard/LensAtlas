# Zoom lens, 13 elements, 6.18 to 46.56 mm, f/1.44 to 2.1

- lens: US5313331A/example-1
- source: US5313331A
- example: Example 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.18 to 46.56
- f_number: 1.44 to 2.1
- half_field_deg: 27 to 3.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system having a short total
length". It has 13 elements and 3 aspheric surfaces. The focal length is 6.18 to 46.56 mm at f/1.44
to 2.1, with a half field of 27 to 3.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.18 | 1.44 | 27 | 0.9 | 15.656 | 5.121 | 3.123 | 1.168443 |
| 2 | 16.963 | 1.57 | 10.5 | 9.896 | 6.66 | 2.946 | 5.298 | 1.169085 |
| 3 | 46.56 | 2.1 | 3.9 | 15.656 | 0.9 | 6.744 | 1.5 | 1.168873 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.0911 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 18.9809 | 5.45 | 1.58913 / 61.18 | element 2 |
| 3 | 429.119 | 0.15 | air |  |
| 4 | 20.9997 | 3.9 | 1.6825 / 44.65 | element 3 |
| 5 | 143.9685 | d5 | air |  |
| 6 | 142.0798 | 0.75 | 1.8061 / 40.95 | element 4 |
| 7 | 6.4665 | 2.95 | air |  |
| 8 | -10.6069 | 0.7 | 1.48749 / 70.2 | element 5 |
| 9 | 9.4209 | 2 | 1.84666 / 23.78 | element 6 |
| 10 | 55.7542 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 10.2778 | 3.6 | 1.6779 / 55.33 | element 7, asphere |
| 13 | -49.8642 | 0.25 | air | asphere |
| 14 | infinity | 1.4 | 1.49216 / 57.5 | element 8 |
| 15 | infinity | 0.25 | air |  |
| 16 | 12.1386 | 3.1 | 1.56873 / 63.16 | element 9 |
| 17 | -35.9472 | 0.4 | air |  |
| 18 | 71.0439 | 0.7 | 1.84666 / 23.78 | element 10 |
| 19 | 6.008 | d19 | air |  |
| 20 | 7.8703 | 3.75 | 1.58913 / 61.18 | element 11, asphere |
| 21 | -48.5346 | d21 | air |  |
| 22 | infinity | 1.6 | 1.51633 / 64.15 | element 12 |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.6 | 1.48749 / 70.2 | element 13 |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.4603 | -8.0521E-05 | -2.0619E-07 | 5.3912E-09 | -5.6085E-10 |
| 13 | -30.0258 | 5.4034E-05 | 4.4209E-07 | -2.2407E-08 | -1.8512E-10 |
| 20 | 0.2111 | -2.0395E-04 | 1.1224E-08 | -3.9445E-07 | 1.1061E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.18 | mm | 0.0247 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 16.963 | mm | 0.0679 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 46.56 | mm | 0.186 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A4 of surface 12 is printed as "-080521 x 10^-4" and A10 as "x 10_-9". Used here: -0.80521 x 10^-4
  and 10^-9.
- P = 1 + K in the formula of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
