# Projection zoom lens, 11 elements in five groups

- lens: US8325421B2/zoom-lens
- source: US8325421B2
- example: Tables 1 to 3 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Zoom lens for projectors in five groups, the last one fixed, with a prism and glass plates in front
of the display. By Premier Image Technology(China) Ltd., from the patent "Zoom projection lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d10 | d12 | d19 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 18.2 | 5.2153 | 16.398 | 13.5166 | 2.767 | 0.1684 | 0 |
| 2 | 23.49 | 5.9418 | 10.509 | 9.951 | 7.811 | 7.838 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.366 | 1.38 | 1.531 / 55.75 | element 1, asphere |
| 2 | 12.695 | 8.695 | air | asphere |
| 3 | -46.313 | 1.796 | 1.516 / 64.198 | element 2 |
| 4 | 39.849 | d4 | air |  |
| 5 | 82.939 | 4.5517 | 1.805 / 25.45 | element 3 |
| 6 | -56.058 | 0.1309 | air |  |
| 7 | 40.56 | 4.39599 | 1.48 / 70.44 | element 4 |
| 8 | -38.189 | 1.10259 | 1.805 / 25.45 | cemented, element 5 |
| 9 | -188.675 | 0.1201817 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 45.786 | 5.405 | 1.48 / 70.44 | element 6 |
| 12 | -46.632 | d12 | air |  |
| 13 | 58.709 | 0.8968 | 1.698 / 30.05 | element 7 |
| 14 | 22.539 | 6.0639 | air |  |
| 15 | -16.505 | 4.9438 | 1.846 / 23.78 | element 8 |
| 16 | 53.026 | 5.6857 | 1.48 / 70.44 | cemented, element 9 |
| 17 | -19.096 | 0.1309 | air |  |
| 18 | 120.809 | 3.1272 | 1.846 / 23.78 | element 10 |
| 19 | -58.9558 | d19 | air |  |
| 20 | 35.3928 | 4.319 | 1.603 / 60.64 | element 11 |
| 21 | -239.1936 | 3.85 | air |  |
| 22 | infinity | 21 | 1.52 / 64.16 | plane plate |
| 23 | infinity | 1.24 | air |  |
| 24 | infinity | 0.55 | 1.52 / 68 | plane plate |
| 25 | infinity | 0.215 | 1.51 / 68 | cemented |
| 26 | infinity | 1.9 | air |  |
| 27 | infinity | 0.5 | 1.458 / 67.82 | plane plate |
| 28 | infinity | 0.2 | 1.51 / 68 | cemented |
| 29 | infinity | 3.087 | air |  |
| 30 | infinity | 0.7 | 1.458 / 67.82 | plane plate |
| 31 | infinity | 1.2 | 1.51 / 68 | cemented |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.2002793 | -5.951076E-06 | -1.035487E-08 | -2.105335E-11 | -6.272113E-14 | 1.737729E-15 | -3.338993E-18 | -5.721236E-21 |
| 2 | -0.4183628 | -3.52941E-06 | -1.076255E-08 | -1.54443E-10 | -6.120549E-13 | -1.052326E-15 | 1.235331E-16 | -5.397007E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.2 | mm | 0.24 | printed | Tables 1 to 3 in text.md |
| f_2 | focal length | position 2 | 23.49 | mm | 0.31 | printed | Tables 1 to 3 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 0 | mm | 1.4 | printed | Tables 1 to 3 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 0 | mm | 1.4 | printed | Tables 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the half field is not smaller than 29 degrees at the wide end.
- The patent prints the indices with two or three decimals (1.48 for a glass of Abbe number 70.44).
  With the catalog glasses of these Abbe numbers (1.48749, 1.80518, 1.84666, 1.5168 and so on) the
  focal lengths are 18.22 and 23.51 mm and the image lies 0.1 to 0.3 mm in front of the printed
  place. With the printed indices the focal lengths are about 1 % longer and the image lies 1.1 to
  1.3 mm behind it.
- The table was read by an AI from the text of the patent and traced before it was taken.
