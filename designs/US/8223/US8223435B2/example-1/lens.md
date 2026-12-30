# Projection zoom lens, 16 elements, 1 to 2.1 mm

- lens: US8223435B2/example-1
- source: US8223435B2
- example: Example 1, in text.md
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
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 | d14 | d16 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.618 | 1.838 | 0.129 | 1.135 | 0.024 | -0.006426862 |
| 2 | 1.54 | not given | not given | 0.287 | 1.164 | 0.905 | 0.587 | 0.802 | -0.01585387 |
| 3 | 2.1 | not given | not given | 0.206 | 0.044 | 1.306 | 0.518 | 1.67 | -0.02975201 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.749 | 0.258 | 1.491 / 57.6 | asphere |
| 2 | -6.806 | 0.082 | air | asphere |
| 3 | 65.413 | 0.094 | 1.8081 / 22.8 |  |
| 4 | 4.003 | 0.089 | 1.5891 / 61.1 |  |
| 5 | 1.301 | 0.601 | air |  |
| 6 | -2.381 | 0.078 | 1.497 / 81.5 |  |
| 7 | 3.184 | d7 | air |  |
| 8 | 4.004 | 0.376 | 1.5955 / 39.2 |  |
| 9 | -3.447 | 0.01 | air |  |
| 10 | 4.973 | 0.141 | 1.8052 / 25.4 |  |
| 11 | 16.741 | d11 | air |  |
| 12 | 2.445 | 0.182 | 1.6034 / 38.0 |  |
| 13 | -2.445 | 0.054 | 1.8052 / 25.4 |  |
| 14 | -5.262 | d14 | air |  |
| 15 | -2.784 | 0.049 | 1.6968 / 55.5 |  |
| 16 | 3.236 | d16 | air |  |
| 17 | 3.974 | 0.056 | 1.834 / 37.2 |  |
| 18 | 1.46 | 0.394 | 1.497 / 81.5 |  |
| 19 | -1.46 | 0.035 | air |  |
| 20 | -1.204 | 0.066 | 1.834 / 37.2 |  |
| 21 | 5.914 | 0.335 | 1.497 / 81.5 |  |
| 22 | -1.56 | 0.009 | air |  |
| 23 | 6.004 | 0.404 | 1.497 / 81.5 |  |
| 24 | -1.72 | d24 | air |  |
| 25 | -2.471 | 0.164 | 1.491 / 57.6 | asphere |
| 26 | -3.587 | 0.014 | air | asphere |
| 27 | -7.109 | 0.191 | 1.8052 / 25.4 |  |
| 28 | -2.681 | 1.96 | air |  |
| 29 | infinity | 1.69 | 1.5163 / 64.1 | plane plate |
| 30 | infinity | d30 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.40949 | -2.16048E-02 | 2.62828E-01 | -1.48178E-01 | -2.97724E-02 | 6.43213E-02 | -4.81675E-03 | -1.77156E-02 | -1.00295E-03 | 9.88286E-03 | -3.30187E-03 |
| 2 | -9.99554 | -1.76603E-02 | 2.26236E-01 | -1.53432E-01 | -2.79709E-03 | 1.35884E-02 | 6.64252E-03 | -7.41642E-04 | -1.32997E-03 | 2.23125E-03 | -1.61665E-03 |
| 25 | 0 | 0 | -6.42221E-02 | -9.4762E-02 | 1.06517E-01 | 5.79861E-02 | -4.48647E-02 | -5.00536E-02 | 3.45129E-02 | 0 | 0 |
| 26 | 0 | 0 | -5.1612E-02 | -7.14236E-02 | 7.87214E-02 | 5.49187E-02 | -2.30056E-02 | -6.17501E-02 | 3.54761E-02 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 |
| f_2 | focal length | position 2 | 1.54 | mm | 0.00616 | printed | Table 1 |
| f_3 | focal length | position 3 | 2.1 | mm | 0.0084 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
