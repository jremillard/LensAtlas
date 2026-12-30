# Projection zoom lens, 15 elements, 1 to 2.1 mm

- lens: US8179606B2/example-7
- source: US8179606B2
- example: Example 7, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display device". It has 15 elements with 2 aspheric surfaces. The focal length is 1 to 2.1 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 | d14 | d16 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.735 | 2.044 | 0.133 | 0.891 | 0.022 | -0.001717532 |
| 2 | 1.54 | not given | not given | 0.291 | 1.161 | 1.091 | 0.426 | 0.856 | -0.0122722 |
| 3 | 2.1 | not given | not given | 0.204 | 0.037 | 1.548 | 0.309 | 1.728 | -0.0279042 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.078 | 0.094 | 1.8081 / 22.8 |  |
| 2 | 1.937 | 0.085 | 1.618 / 63.3 |  |
| 3 | 1.249 | 0.41 | air |  |
| 4 | 15.748 | 0.218 | 1.491 / 57.6 | asphere |
| 5 | 2.556 | 0.449 | air | asphere |
| 6 | -2.586 | 0.078 | 1.497 / 81.5 |  |
| 7 | 4.272 | d7 | air |  |
| 8 | 5.611 | 0.286 | 1.5955 / 39.2 |  |
| 9 | -4.593 | 0.01 | air |  |
| 10 | 4.582 | 0.2 | 1.6477 / 33.8 |  |
| 11 | -25.188 | d11 | air |  |
| 12 | 2.695 | 0.189 | 1.6034 / 38.0 |  |
| 13 | -2.42 | 0.056 | 1.8052 / 25.4 |  |
| 14 | -5.52 | d14 | air |  |
| 15 | -2.592 | 0.052 | 1.5174 / 52.4 |  |
| 16 | 2.896 | d16 | air |  |
| 17 | 6.718 | 0.059 | 1.8 / 45.8 |  |
| 18 | 1.337 | 0.382 | 1.497 / 81.5 |  |
| 19 | -1.377 | 0.042 | air |  |
| 20 | -1.105 | 0.07 | 1.834 / 37.2 |  |
| 21 | 101.53 | 0.327 | 1.497 / 81.5 |  |
| 22 | -1.468 | 0.009 | air |  |
| 23 | 7.152 | 0.433 | 1.497 / 81.5 |  |
| 24 | -1.654 | d24 | air |  |
| 25 | 7.598 | 0.147 | 1.8052 / 25.4 |  |
| 26 | -25.045 | 1.732 | air |  |
| 27 | infinity | 1.689 | 1.5163 / 64.1 | plane plate |
| 28 | infinity | d28 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 108.20818 | -3.43308E-03 | 2.63749E-01 | -1.22169E-02 | -3.11665E-01 | 1.54259E-01 | 1.51678E-01 | -9.24327E-02 | -8.26828E-02 | 8.65208E-02 | -2.56756E-02 |
| 5 | 1.35682 | 6.00775E-03 | 1.66413E-01 | 1.57693E-01 | -5.57363E-01 | 2.56234E-01 | 1.37658E-01 | -2.37595E-02 | -1.04673E-01 | -1.8877E-02 | 3.25966E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 13 |
| f_2 | focal length | position 2 | 1.54 | mm | 0.00616 | printed | Table 13 |
| f_3 | focal length | position 3 | 2.1 | mm | 0.0084 | printed | Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this surface the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
