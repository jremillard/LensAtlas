# Projection zoom lens, 16 elements, 1 to 2 mm

- lens: US8223435B2/example-5
- source: US8223435B2
- example: Example 5, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display device". It has 16 elements with 6 aspheric surfaces. The focal length is 1 to 2 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d13 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.726 | 2.553 | 0.384 | 0.021 | -0.004785848 |
| 2 | 1.54 | not given | not given | 0.392 | 1.107 | 1.224 | 0.96 | -0.01403538 |
| 3 | 2 | not given | not given | 0.389 | 0.035 | 1.536 | 1.723 | -0.02441589 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.438 | 0.228 | 1.491 / 57.6 | asphere |
| 2 | -2.621 | 0.073 | air | asphere |
| 3 | -32.372 | 0.088 | 1.5891 / 61.1 |  |
| 4 | 1.304 | 0.47 | air |  |
| 5 | -3.963 | 0.078 | 1.618 / 63.3 |  |
| 6 | 3.286 | d6 | air |  |
| 7 | 17.884 | 0.203 | 1.5814 / 40.7 |  |
| 8 | -4.366 | 0.009 | air |  |
| 9 | 3.24 | 0.182 | 1.7283 / 28.5 |  |
| 10 | 17.727 | d10 | air |  |
| 11 | 2.992 | 0.265 | 1.6103 / 38.3 |  |
| 12 | -2.017 | 0.058 | 1.8052 / 25.4 |  |
| 13 | -3.947 | d13 | air |  |
| 14 | -2.111 | 0.052 | 1.804 / 46.6 |  |
| 15 | 112.724 | 0.116 | air |  |
| 16 | -1.632 | 0.217 | 1.5686 / 58.6 | asphere |
| 17 | -1.064 | 0.009 | air | asphere |
| 18 | -33.274 | 0.059 | 1.804 / 46.6 |  |
| 19 | 1.588 | 0.333 | 1.497 / 81.5 |  |
| 20 | -1.381 | 0.035 | air |  |
| 21 | -1.14 | 0.07 | 1.834 / 37.2 |  |
| 22 | 3.319 | 0.341 | 1.497 / 81.5 |  |
| 23 | -1.799 | 0.009 | air |  |
| 24 | 7.47 | 0.468 | 1.497 / 81.5 |  |
| 25 | -1.41 | d25 | air |  |
| 26 | -5.293 | 0.164 | 1.491 / 57.6 | asphere |
| 27 | 67.625 | 0.009 | air | asphere |
| 28 | 166.69 | 0.213 | 1.8052 / 25.4 |  |
| 29 | -3.508 | 1.978 | air |  |
| 30 | infinity | 1.692 | 1.5163 / 64.1 | plane plate |
| 31 | infinity | d31 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.242 | -1.79508E-02 | 4.07493E-01 | -2.16432E-01 | -4.87376E-02 | 6.29978E-02 | 1.0908E-02 | -1.28056E-02 | -5.00715E-03 | 3.5817E-03 | 5.76956E-04 |
| 2 | 0.2926 | -1.45259E-02 | 3.66187E-01 | -2.05799E-01 | -3.28608E-03 | 6.60294E-03 | 1.48786E-03 | 1.68364E-03 | 4.52616E-03 | 4.83603E-03 | -4.16043E-03 |
| 16 | 0 | 0 | -2.42752E-01 | 0 | -2.11133E-01 | 0 | -7.07746E-01 | 0 | 1.00116E+00 | 0 | 0 |
| 17 | 0 | 0 | -1.14153E-01 | 0 | -8.63096E-02 | 0 | -4.29166E-01 | 0 | 4.52795E-01 | 0 | 0 |
| 26 | 0 | 0 | -1.00809E-01 | -2.07625E-03 | 5.23353E-02 | 2.09609E-05 | -1.38391E-02 | 3.36511E-03 | -9.22151E-04 | 0 | 0 |
| 27 | 0 | 0 | -9.33934E-02 | 5.27378E-03 | 4.08235E-02 | 1.13204E-02 | -9.36726E-03 | -1.63296E-02 | 9.61718E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 9 |
| f_2 | focal length | position 2 | 1.54 | mm | 0.00616 | printed | Table 9 |
| f_3 | focal length | position 3 | 2 | mm | 0.008 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this surface the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
