# Projection zoom lens, 16 elements, 1 to 2.1 mm

- lens: US8179606B2/example-5
- source: US8179606B2
- example: Example 5, in text.md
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
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 | d14 | d16 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.513 | 2.936 | 0.256 | 0.411 | 0.021 | 0.0007227688 |
| 2 | 1.5 | not given | not given | 0.212 | 1.638 | 1.249 | 0.166 | 0.871 | -0.007383578 |
| 3 | 2.1 | not given | not given | 0.163 | 0.038 | 1.663 | 0.166 | 2.107 | -0.02681158 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.323 | 0.238 | 1.491 / 57.6 | asphere |
| 2 | -2.599 | 0.094 | air | asphere |
| 3 | infinity | 0.114 | 1.8081 / 22.8 |  |
| 4 | 4.645 | 0.095 | 1.618 / 63.3 |  |
| 5 | 1.377 | 0.734 | air |  |
| 6 | -2.288 | 0.081 | 1.497 / 81.5 |  |
| 7 | 5.483 | d7 | air |  |
| 8 | 4.907 | 0.376 | 1.62 / 36.3 |  |
| 9 | -4.545 | 0.01 | air |  |
| 10 | 9.576 | 0.195 | 1.699 / 30.1 |  |
| 11 | -12.726 | d11 | air |  |
| 12 | 3.201 | 0.199 | 1.5955 / 39.2 |  |
| 13 | -2.959 | 0.068 | 1.8052 / 25.4 |  |
| 14 | -5.317 | d14 | air |  |
| 15 | -1.962 | 0.06 | 1.804 / 46.6 |  |
| 16 | 64.1 | d16 | air |  |
| 17 | -2.947 | 0.293 | 1.5686 / 58.6 | asphere |
| 18 | -1.274 | 0.009 | air | asphere |
| 19 | -9.729 | 0.064 | 1.804 / 46.6 |  |
| 20 | 1.611 | 0.447 | 1.497 / 81.5 |  |
| 21 | -1.402 | 0.039 | air |  |
| 22 | -1.226 | 0.072 | 1.8061 / 40.9 |  |
| 23 | 23.886 | 0.319 | 1.497 / 81.5 |  |
| 24 | -2.062 | 0.01 | air |  |
| 25 | 14.472 | 0.529 | 1.497 / 81.5 |  |
| 26 | -1.567 | d26 | air |  |
| 27 | 6.945 | 0.167 | 1.8052 / 25.4 |  |
| 28 | infinity | 2.275 | air |  |
| 29 | infinity | 1.716 | 1.5163 / 64.1 | plane plate |
| 30 | infinity | d30 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.54123 | -6.23864E-03 | 3.4273E-01 | -1.81621E-01 | -2.03048E-02 | 3.80876E-02 | 6.77609E-03 | -6.38258E-03 | -2.98989E-03 | 2.01084E-03 | -9.51649E-05 |
| 2 | -1.86615 | -4.33948E-04 | 2.69552E-01 | -1.36321E-01 | -2.44915E-02 | 1.23757E-02 | 8.94411E-03 | 1.34887E-03 | -1.80234E-03 | -7.85928E-04 | 2.95652E-04 |
| 17 | 0 | 0 | -1.76829E-01 | 0 | -1.22854E-01 | 0 | -2.32882E-01 | 0 | -1.00256E-01 | 0 | 0 |
| 18 | 0 | 0 | -7.95212E-02 | 0 | -6.53347E-02 | 0 | -1.24811E-01 | 0 | -8.90628E-02 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 9 |
| f_2 | focal length | position 2 | 1.5 | mm | 0.006 | printed | Table 9 |
| f_3 | focal length | position 3 | 2.1 | mm | 0.0084 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this surface the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
