# Zoom lens, 3 elements, 24 to 45.12 mm, f/6.73 to 12.66

- lens: US6147813A/example-7
- source: US6147813A
- example: Example 7 in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24 to 45.12
- f_number: 6.73 to 12.66
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens". It has 3 elements and 3
aspheric surfaces. The focal length is 24 to 45.12 mm at f/6.73 to 12.66. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K is printed as the usual conic constant.

## System

- Object at infinity.
- Stop: not given. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d6 |
|---|---|---|---|---|
| 1 | 24 | 6.73 | 17.0273 | 5.308541 |
| 2 | 33.6 | 9.42 | 12.3284 | 16.13552 |
| 3 | 45.12 | 12.66 | 9.32904 | 29.12819 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.8996 | 3 | 1.755 / 27.6 | element 1, asphere |
| 2 | 487.302 | 1.08 | air | asphere |
| 3 | 53.2066 | 3 | 1.62668 / 58.9835 | element 2 |
| 4 | -9.06012 | d4 | air |  |
| 5 | -12.2814 | 1 | 1.624288 / 59.445 | element 3, asphere |
| 6 | -187.372 | d6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 6.21525 | -4.45304E-04 | 4.70462E-06 | -3.82314E-07 | 1.03888E-08 |
| 2 | -30 | -1.37107E-04 | 5.86572E-06 | -1.75467E-07 | 1.23349E-08 |
| 5 | 0.553798 | 1.94252E-05 | -7.41574E-08 | 4.70217E-09 | 8.32036E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24 | mm | 0.096 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 33.6 | mm | 0.134 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 45.12 | mm | 0.18 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the focal lengths are printed as 28.00, 34.20 and 52.64, the same as in
  examples 5 and 6. The table gives 24.00, 33.60 and 45.12 mm at the three printed spaces d4, the
  focal lengths of example 1; they are taken here.
- The table was read by an AI from the text of the patent and traced before it was taken.
