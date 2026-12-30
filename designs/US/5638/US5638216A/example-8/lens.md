# Zoom lens, 12 elements, 1 to 7.51 mm, f/1.6 to 2.2

- lens: US5638216A/example-8
- source: US5638216A
- example: Example 8 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.51
- f_number: 1.6 to 2.2
- half_field_deg: 27.7 to 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 1 aspheric
surface. The focal length is 1 to 7.51 mm at f/1.6 to 2.2, with a half field of 27.7 to 4 degrees.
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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 27.7 | 0.1 | 2.6 | 0.67 | 0.459357 |
| 2 | 1.58 | not given | not given | 0.81 | 1.9 | 0.45 | 0.6735303 |
| 3 | 7.51 | 2.2 | 4 | 2.46 | 0.25 | 1.01 | 0.09858564 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.8399 | 0.175 | 1.80518 / 25.4 | element 1 |
| 2 | 3.4208 | 0.6625 | 1.62299 / 58.2 | element 2 |
| 3 | -22.2667 | 0.025 | air |  |
| 4 | 2.7878 | 0.4875 | 1.6968 / 55.5 | element 3 |
| 5 | 7.4166 | d5 | air |  |
| 6 | 11.6424 | 0.125 | 1.7725 / 49.6 | element 4 |
| 7 | 1.0546 | 0.36 | air |  |
| 8 | -3.2669 | 0.1 | 1.6968 / 55.5 | element 5 |
| 9 | 1.4918 | 0.125 | air |  |
| 10 | 1.7228 | 0.3125 | 1.84666 / 23.8 | element 6 |
| 11 | 9.0137 | d11 | air |  |
| 12 | infinity | 0.1875 | air | stop |
| 13 | 1.9953 | 0.6625 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -2.3549 | 0.025 | air |  |
| 15 | -16.7755 | 0.2875 | 1.60311 / 60.7 | element 8 |
| 16 | -5.2583 | 0.072 | air |  |
| 17 | -2.5776 | 0.1125 | 1.69895 / 30.1 | element 9 |
| 18 | 10.749 | d18 | air |  |
| 19 | 2.9101 | 0.3546 | 1.48749 / 70.2 | element 10 |
| 20 | -17.6118 | 0.0188 | air |  |
| 21 | 1.8604 | 0.125 | 1.84666 / 23.8 | element 11 |
| 22 | 1.21 | 0.0615 | air |  |
| 23 | 1.6192 | 0.3255 | 1.60311 / 60.7 | element 12 |
| 24 | infinity | 0.75 | air |  |
| 25 | infinity | 0.7462 | 1.51633 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -3.25762E-02 | -1.0498E-02 | 2.8759E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 8 in text.md |
| f_2 | focal length | position 2 | 1.58 | mm | 0.00632 | printed | Example 8 in text.md |
| f_3 | focal length | position 3 | 7.51 | mm | 0.03 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 18 is printed as -2.5776, the same as surface 17. That is an error of the
  print: a lens with two equal radii does not give the focal lengths. The radius 10.749 is
  calculated from them; it gives all three within 0.3 % and a sharp picture. Its true value may
  differ by about 1 %.
- The lens is given for a shortest focal length of 1 mm. Real sizes follow by multiplying all
  lengths.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.00073 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
