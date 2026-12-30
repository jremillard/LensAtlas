# Zoom lens, 8 elements, 38 to 102.499 mm, f/4.671 to 10.835

- lens: US6327100B1/example-18
- source: US6327100B1
- example: Example 18 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 102.499
- f_number: 4.671 to 10.835
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 4
aspheric surfaces. The focal length is 38 to 102.499 mm at f/4.671 to 10.835. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d3 | d6 | d9 | d15 |
|---|---|---|---|---|---|---|
| 1 | 38 | 4.671 | 2 | 0.68973 | 7.33769 | 7.582 |
| 2 | 71 | 7.893 | 6.30857 | 0.64113 | 3.11753 | 27.923 |
| 3 | 102.499 | 10.835 | 8.23895 | 0.7 | 1.44528 | 46.955 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.8785 | 2.75 | 1.48749 / 70.23 | element 1, asphere |
| 2 | 562.7049 | 1 | 1.79952 / 42.22 | element 2 |
| 3 | 25.1515 | d3 | air |  |
| 4 | -20.0313 | 0.78 | 1.48749 / 70.23 | element 3 |
| 5 | 158.2946 | 1.056 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | 11.5132 | 3.17 | 1.80518 / 25.42 | element 4 |
| 8 | 7.0364 | 4.65 | 1.57135 / 52.95 | element 5 |
| 9 | -21.3857 | d9 | air | asphere |
| 10 | -10.5733 | 1 | 1.788 / 47.37 | element 6, asphere |
| 11 | -106.065 | 0.1 | air |  |
| 12 | -106.758 | 3.2 | 1.84666 / 23.78 | element 7 |
| 13 | -18.1519 | 2.4137 | air |  |
| 14 | -11.3561 | 1 | 1.788 / 47.37 | element 8, asphere |
| 15 | -26 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.3648E-06 | -2.5481E-07 | 1.0741E-08 | -1.2945E-10 |
| 9 | 0 | 1.6387E-04 | 2.7074E-06 | -4.876E-08 | 4.3112E-10 |
| 10 | 0 | 1.2054E-04 | 3.0604E-06 | -3.4777E-08 | 2.2971E-10 |
| 14 | 0 | 9.7476E-06 | 7.9913E-08 | -7.7106E-09 | 9.4422E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | Example 18 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.582 | mm | 0.228 | printed | Example 18 in text.md |
| f_2 | focal length | position 2 | 71 | mm | 0.284 | printed | Example 18 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.923 | mm | 0.426 | printed | Example 18 in text.md |
| f_3 | focal length | position 3 | 102.499 | mm | 0.41 | printed | Example 18 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 46.955 | mm | 0.614994 | printed | Example 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
