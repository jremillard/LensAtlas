# Projection lens, 14 elements, 9.69 mm, f/2.2

- lens: US7965449B2/example-8
- source: US7965449B2
- example: Table 8 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 9.69
- f_number: 2.2
- half_field_deg: 50.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 14 elements and 4 aspheric surfaces. The focal length is 9.69 mm at f/2.2, with a half field of
50.7 degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d6 | d9 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 9.69 | infinity | 2.2 | 50.7 | 19.84 | 27.87 | 0.01191499 |
| 2 | 9.69 | 1200 | 2.2 | 50.7 | 18.22 | 29.49 | 0.008857666 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71.427 | 7 | 1.491 / 57.6 | element 1, asphere |
| 2 | -437.949 | 9.71 | air | asphere |
| 3 | 40.765 | 2.2 | 1.5168 / 64.2 | element 2 |
| 4 | 25.116 | 7.55 | air |  |
| 5 | 124.983 | 1.8 | 1.84666 / 23.8 | element 3 |
| 6 | 18.705 | d6 | air |  |
| 7 | -23.683 | 1.5 | 1.64 / 60.2 | element 4 |
| 8 | 301.481 | 5 | 1.64769 / 33.8 | element 5 |
| 9 | -31.075 | d9 | air |  |
| 10 | 46.271 | 2.95 | 1.84666 / 23.8 | element 6 |
| 11 | -560.415 | -1 | air |  |
| 12 | infinity | 12.47 | air | stop |
| 13 | 26.404 | 1.2 | 1.83481 / 42.7 | element 7 |
| 14 | 17.241 | 8.43 | 1.48749 / 70.4 | element 8 |
| 15 | -29.91 | 0.1 | air |  |
| 16 | -28.573 | 1.95 | 1.83481 / 42.7 | element 9 |
| 17 | 25.465 | 7.76 | 1.5168 / 64.2 | element 10 |
| 18 | -31.723 | 2.27 | air |  |
| 19 | 3481.75 | 3.2 | 1.51007 / 56.2 | element 11, asphere |
| 20 | -199.986 | 2.4 | air | asphere |
| 21 | -140.435 | 1.5 | 1.84666 / 23.8 | element 12 |
| 22 | 33.847 | 6.39 | 1.497 / 81.6 | element 13 |
| 23 | -63.863 | 0.4 | air |  |
| 24 | 51.608 | 8.48 | 1.497 / 81.6 | element 14 |
| 25 | -34.802 | 12.2 | air |  |
| 26 | infinity | 26.3 | 1.51633 / 64.1 | glass block or cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.2 | 1.5982805E-04 | 1.926191E-05 | -6.0579522E-07 | 3.2229307E-09 | 1.1245388E-10 | -3.8068485E-13 | -1.9421366E-14 | -1.5528181E-16 | -1.566169E-19 | 8.3666924E-20 | 0 | 0 | 0 | 0 |
| 2 | -4.7978309 | 2.0256023E-04 | 9.86627E-06 | -1.0879106E-07 | -4.782424E-09 | -6.1037785E-11 | 4.4385357E-13 | 3.8630603E-14 | 6.1553576E-16 | 8.2436488E-18 | -4.6605856E-19 | 0 | 0 | 0 | 0 |
| 19 | -1 | 0 | 2.3294883E-05 | -4.4428306E-06 | 1.3581295E-07 | 4.2445477E-08 | -3.0676933E-09 | -3.1339415E-11 | 5.9757058E-12 | 3.8872992E-17 | 1.1167434E-15 | 1.4272859E-16 | 1.3132091E-17 | -6.7638973E-19 | -1.0360846E-19 |
| 20 | -1 | 0 | 3.1617149E-05 | -4.6207882E-06 | 2.919822E-07 | 4.634069E-09 | 7.7808553E-10 | -2.2553849E-10 | 1.0192641E-11 | 7.8368581E-16 | 2.6020992E-16 | 1.3459554E-17 | -4.9950367E-18 | 1.8731157E-18 | -1.6189195E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.69 | mm | 0.0388 | printed | Table 8 in text.md |
| f_2 | focal length | position 2 | 9.69 | mm | 0.0388 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two focus settings: an object at infinity and at 1.2 m. The spaces d6 and d9 change.
- The table was read by an AI from the text of the patent and traced before it was taken.
