# Projection zoom lens, 16 elements, 1 to 2.1 mm

- lens: US8223435B2/example-4
- source: US8223435B2
- example: Example 4, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display device". It has 16 elements with 4 aspheric surfaces. The focal length is 1 to 2.1 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.25 behind surface 16, calculated.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 | d14 | d16 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.554 | 2.078 | 0.139 | 1.02 | 0.02 | 0.003636758 |
| 2 | 1.54 | not given | not given | 0.243 | 1.31 | 0.935 | 0.502 | 0.821 | -0.004587051 |
| 3 | 2.1 | not given | not given | 0.186 | 0.046 | 1.263 | 0.503 | 1.813 | -0.01728708 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.386 | 0.258 | 1.491 / 57.6 | asphere |
| 2 | -6.18 | 0.072 | air | asphere |
| 3 | infinity | 0.094 | 1.8081 / 22.8 |  |
| 4 | 3.963 | 0.087 | 1.5891 / 61.1 |  |
| 5 | 1.312 | 0.6 | air |  |
| 6 | -2.345 | 0.078 | 1.497 / 81.5 |  |
| 7 | 3.54 | d7 | air |  |
| 8 | 3.914 | 0.376 | 1.5955 / 39.2 |  |
| 9 | -3.492 | 0.01 | air |  |
| 10 | 5.577 | 0.136 | 1.8052 / 25.4 |  |
| 11 | 18.581 | d11 | air |  |
| 12 | 2.469 | 0.187 | 1.62 / 36.3 |  |
| 13 | -2.469 | 0.054 | 1.8052 / 25.4 |  |
| 14 | -5.604 | d14 | air |  |
| 15 | -2.42 | 0.049 | 1.6204 / 60.3 |  |
| 16 | 3.293 | d16 | air |  |
| 17 | 3.688 | 0.056 | 1.834 / 37.2 |  |
| 18 | 1.445 | 0.408 | 1.497 / 81.5 |  |
| 19 | -1.445 | 0.036 | air |  |
| 20 | -1.194 | 0.073 | 1.834 / 37.2 |  |
| 21 | 7.187 | 0.336 | 1.497 / 81.5 |  |
| 22 | -1.626 | 0.009 | air |  |
| 23 | 7.038 | 0.411 | 1.497 / 81.5 |  |
| 24 | -1.724 | d24 | air |  |
| 25 | -2.815 | 0.198 | 1.8052 / 25.4 |  |
| 26 | -1.837 | 0.014 | air |  |
| 27 | -23.727 | 0.165 | 1.491 / 57.6 | asphere |
| 28 | 101.544 | 1.872 | air | asphere |
| 29 | infinity | 1.69 | 1.5163 / 64.1 | plane plate |
| 30 | infinity | d30 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.94258 | -8.0664E-03 | 2.20829E-01 | -1.10864E-01 | -3.92618E-02 | 6.06818E-02 | -3.54785E-03 | -1.69356E-02 | -1.3112E-03 | 9.48391E-03 | -3.1099E-03 |
| 2 | -9.1886 | -6.29397E-03 | 1.89092E-01 | -1.33392E-01 | 5.92269E-03 | 9.55112E-03 | 2.56187E-03 | -1.55805E-03 | -4.26487E-04 | 3.03065E-03 | -1.84422E-03 |
| 27 | 0 | 0 | -2.41684E-01 | -9.06829E-02 | 4.80509E-02 | 5.73358E-02 | -1.17728E-02 | -5.7004E-02 | 4.23772E-02 | 0 | 0 |
| 28 | 0 | 0 | -2.25678E-01 | -1.02322E-01 | 1.01576E-01 | 4.66553E-02 | -2.70768E-02 | -3.39232E-02 | 2.53492E-02 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 7 |
| f_2 | focal length | position 2 | 1.54 | mm | 0.00616 | printed | Table 7 |
| f_3 | focal length | position 3 | 2.1 | mm | 0.0084 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this place the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
