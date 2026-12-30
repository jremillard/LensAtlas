# Zoom lens, 13 elements, 29 to 101.37 mm, f/3.42 to 8.2

- lens: US5691851A/example-43
- source: US5691851A
- example: Example 43 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 101.37
- f_number: 3.42 to 8.2
- half_field_deg: 36.75 to 12.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements and 1 aspheric
surface. The focal length is 29 to 101.37 mm at f/3.42 to 8.2, with a half field of 36.75 to 12.05
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.42 | 36.75 | 9.3 | 1.8 | 2.98 | 15.38 | 6.813041 |
| 2 | 52.82 | not given | not given | 5.88 | 5.56 | 2.45 | 7.04 | 26.63745 |
| 3 | 101.37 | 8.2 | 12.05 | 1.74 | 10.9 | 0.8 | 0.97 | 59.44209 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -114.83 | 1.3 | 1.77249 / 49.6 | element 1 |
| 2 | 21.12 | 3.3 | air |  |
| 3 | 32.47 | 2.5 | 1.80518 / 25.4 | element 2 |
| 4 | 113.62 | d4 | air |  |
| 5 | 35.32 | 1 | 1.80518 / 25.4 | element 3 |
| 6 | 17.88 | 3.1 | 1.48749 / 70.2 | element 4 |
| 7 | -697.99 | 0.2 | air |  |
| 8 | 22.07 | 3.5 | 1.48749 / 70.2 | element 5 |
| 9 | -39.47 | d9 | air |  |
| 10 | -23.11 | 1 | 1.71999 / 50.3 | element 6 |
| 11 | 17 | 2.5 | 1.68893 / 31.1 | element 7 |
| 12 | -119.13 | d12 | air |  |
| 13 | infinity | 1.1 | air | stop |
| 14 | 569.24 | 1.5 | 1.69894 / 30.1 | element 8 |
| 15 | -65.51 | 0.12 | air |  |
| 16 | 90.69 | 1.1 | 1.84665 / 23.8 | element 9 |
| 17 | 22.61 | 3.7 | 1.58312 / 59.4 | element 10 |
| 18 | -22.21 | d18 | air | asphere |
| 19 | -135.4 | 2.2 | 1.80518 / 25.4 | element 11 |
| 20 | -46 | 1.58 | air |  |
| 21 | -70.09 | 1.8 | 1.77249 / 49.6 | element 12 |
| 22 | 337.46 | 4 | air |  |
| 23 | -20.42 | 1.5 | 1.77249 / 49.6 | element 13 |
| 24 | 802.78 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 18 | -0.3871 | 1.348E-05 | 3.546E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Example 43 in text.md |
| f_2 | focal length | position 2 | 52.82 | mm | 0.211 | printed | Example 43 in text.md |
| f_3 | focal length | position 3 | 101.37 | mm | 0.405 | printed | Example 43 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant of surface 18 is printed as -3.871 e+01; the lens is only sharp with 10^-1.
- The radius of surface 9 is printed as "-39 47" without its point.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.007 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
