# Projection zoom lens, 17 elements, 1 to 2.3 mm

- lens: US8223435B2/example-2
- source: US8223435B2
- example: Example 2, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display device". It has 17 elements with 6 aspheric surfaces. The focal length is 1 to 2.3 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 | d14 | d16 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.556 | 2.564 | 0.216 | 0.525 | 0.021 | 0.002919357 |
| 2 | 1.6 | not given | not given | 0.206 | 1.477 | 1.077 | 0.187 | 0.934 | -0.007319673 |
| 3 | 2.3 | not given | not given | 0.177 | 0.037 | 1.426 | 0.168 | 2.074 | -0.02710726 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.414 | 0.239 | 1.491 / 57.6 | asphere |
| 2 | -2.64 | 0.132 | air | asphere |
| 3 | infinity | 0.114 | 1.8081 / 22.8 |  |
| 4 | 4.23 | 0.096 | 1.618 / 63.3 |  |
| 5 | 1.294 | 0.637 | air |  |
| 6 | -2.468 | 0.081 | 1.497 / 81.5 |  |
| 7 | 4.357 | d7 | air |  |
| 8 | 4.284 | 0.319 | 1.699 / 30.1 |  |
| 9 | -5.456 | 0.01 | air |  |
| 10 | 13.163 | 0.142 | 1.7552 / 27.5 |  |
| 11 | -20.697 | d11 | air |  |
| 12 | 2.841 | 0.209 | 1.6129 / 37.0 |  |
| 13 | -2.147 | 0.06 | 1.8052 / 25.4 |  |
| 14 | -4.29 | d14 | air |  |
| 15 | -2.121 | 0.055 | 1.804 / 46.6 |  |
| 16 | 7.367 | d16 | air |  |
| 17 | -5.251 | 0.224 | 1.5686 / 58.6 | asphere |
| 18 | -1.405 | 0.01 | air | asphere |
| 19 | 122.071 | 0.064 | 1.804 / 46.6 |  |
| 20 | 1.883 | 0.378 | 1.497 / 81.5 |  |
| 21 | -1.403 | 0.038 | air |  |
| 22 | -1.203 | 0.072 | 1.8061 / 40.9 |  |
| 23 | 2.924 | 0.383 | 1.497 / 81.5 |  |
| 24 | -2.159 | 0.01 | air |  |
| 25 | 8.147 | 0.534 | 1.497 / 81.5 |  |
| 26 | -1.477 | d26 | air |  |
| 27 | -3.22 | 0.168 | 1.491 / 57.6 | asphere |
| 28 | -6.45 | 0.01 | air | asphere |
| 29 | -5.19 | 0.193 | 1.8052 / 25.4 |  |
| 30 | -2.631 | 2.276 | air |  |
| 31 | infinity | 1.717 | 1.5163 / 64.1 | plane plate |
| 32 | infinity | d32 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.8259 | -9.57258E-03 | 3.8347E-01 | -2.32984E-01 | -2.22317E-03 | 4.50008E-02 | 4.14162E-03 | -8.72077E-03 | -2.53071E-03 | 2.68364E-03 | -2.82519E-04 |
| 2 | -2.24103 | -3.40605E-03 | 3.13404E-01 | -1.9272E-01 | -8.7929E-03 | 1.76288E-02 | 8.90924E-03 | 5.27592E-04 | -2.3215E-03 | -8.85631E-04 | 4.16303E-04 |
| 17 | 0 | 0 | -1.35166E-01 | 0 | -1.26873E-01 | 0 | -1.67517E-01 | 0 | 1.79226E-01 | 0 | 0 |
| 18 | 0 | 0 | -7.30848E-02 | 0 | -6.97596E-02 | 0 | -1.99401E-01 | 0 | 1.48971E-01 | 0 | 0 |
| 27 | 0 | 0 | -1.09369E-01 | 3.38263E-04 | 4.84136E-02 | -1.04148E-02 | -5.35689E-03 | 1.09867E-02 | -7.1461E-03 | 0 | 0 |
| 28 | 0 | 0 | -9.54722E-02 | 1.32362E-02 | 2.68614E-02 | 9.50946E-03 | -4.36643E-03 | -7.39309E-03 | 2.55718E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 |
| f_2 | focal length | position 2 | 1.6 | mm | 0.0064 | printed | Table 3 |
| f_3 | focal length | position 3 | 2.3 | mm | 0.0092 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this surface the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
