# Zoom lens, 7 elements, 39.9007 to 123.5028 mm, f/5.74 to 11.98

- lens: US6577452B2/embodiment-4
- source: US6577452B2
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.9007 to 123.5028
- f_number: 5.74 to 11.98
- half_field_deg: 27.59 to 9.68
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 7
elements and 3 aspheric surfaces. The focal length is 39.9007 to 123.5028 mm at f/5.74 to 11.98,
with a half field of 27.59 to 9.68 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 39.9007 | 5.74 | 27.59 | 2.2046 | 13.2667 | 11.1723 |
| 2 | 81.8141 | 9.81 | 14.355 | 8.5849 | 5.131 | 37.1314 |
| 3 | 123.5028 | 11.98 | 9.68 | 14.3349 | 0.8 | 57.5245 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.2943 | 2.8 | 1.497 / 81.61 | element 1 |
| 2 | -42.396 | 0.8 | 1.6727 / 32.11 | element 2 |
| 3 | -144.4834 | d3 | air |  |
| 4 | -15.7429 | 1.25 | 1.83481 / 42.72 | element 3 |
| 5 | 30.634 | 1.6 | 1.62004 / 36.26 | element 4 |
| 6 | -45.2733 | 2.65 | air |  |
| 7 | infinity | 1 | air |  |
| 8 | 25.9836 | 2.2 | 1.5145 / 63.05 | element 5 |
| 9 | -13.8869 | 0.1 | air | asphere |
| 10 | infinity | d10 | air | stop |
| 11 | -89.3279 | 2.3 | 1.68893 / 31.16 | element 6, asphere |
| 12 | -26.9718 | 3.6 | air | asphere |
| 13 | -9.2997 | 1 | 1.804 / 46.58 | element 7 |
| 14 | -59.7582 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -2.8225 | -5.2595E-05 | 2.5053E-06 | -1.923E-07 | 5.4444E-09 |
| 11 | -10 | 5.5733E-05 | 1.4444E-07 | -3.4156E-11 | -4.6939E-11 |
| 12 | 8.7109 | 1.1916E-05 | 1.0025E-06 | -2.1225E-08 | 1.3722E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.9007 | mm | 0.16 | printed | Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.1723 | mm | 0.2394042 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 81.8141 | mm | 0.327 | printed | Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 37.1314 | mm | 0.4908846 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 123.5028 | mm | 0.494 | printed | Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 57.5245 | mm | 0.7410168 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent writes the conic constant as kappa in 1 - kappa c² y²; the table here gives K = kappa -
  1.
- The table was read by an AI from the text of the patent and traced before it was taken.
