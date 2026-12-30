# Wide-angle zoom lens, 11 elements, 26 to 50.23 mm, f/3.4 to f/4.7, diffractive

- lens: US7738182B2/embodiment-5
- source: US7738182B2
- example: Fifth Numerical Embodiment, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 26 to 50.23
- f_number: 3.4 to 4.7
- half_field_deg: 39.75 to 23.3
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens for cameras by Canon from the patent "Image pickup optical system and image
pickup apparatus including the same". It has 11 elements. A diffractive face corrects the color
errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d20 |
|---|---|---|---|---|---|
| 1 | 26 | 3.4 | 39.75 | 22.78 | 38.611 |
| 2 | 39 | 4 | 29 | 7.71 | 50.313 |
| 3 | 50.23 | 4.7 | 23.3 | 0.98 | 60.409 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.305 | 1.71 | 1.67790 / 55.34 | element 1 |
| 2 | 14.992 | 7.75 | air | asphere |
| 3 | -69.912 | 1.44 | 1.49700 / 81.54 | element 2 |
| 4 | -818.638 | 4.4 | air |  |
| 5 | 29.683 | 1.98 | 1.80518 / 25.42 | element 3 |
| 6 | 43.129 | d6 | air |  |
| 7 | 31.681 | 2.4 | 1.60300 / 65.44 | element 4 |
| 8 | 166.875 | 2 | air |  |
| 9 | infinity | 3 | air | stop |
| 10 | 25.894 | 7 | 1.72000 / 43.69 | element 5 |
| 11 | -16 | 1.1 | 1.80440 / 39.59 | element 6 |
| 12 | 37.802 | 0.12 | air |  |
| 13 | 20.609 | 2.06 | 1.67790 / 55.34 | element 7 |
| 14 | 84.473 | 0.99 | 1.80518 / 25.42 | element 8 |
| 15 | 19.578 | 2.24 | air | asphere |
| 16 | -66.137 | 1.5 | 1.72047 / 34.70 | element 9 |
| 17 | -27.445 | 1 | 1.72047 / 34.70 | diffractive, element 10 |
| 18 | -22.799 | 1.7 | air |  |
| 19 | 35.354 | 1.55 | 1.69680 / 55.53 | element 11 |
| 20 | 29.726 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.7561357 | 1.490985E-05 | 3.294366E-08 | 1.618048E-10 |
| 15 | -0.07416346 | 2.116973E-05 | -3.040086E-08 | -2.361996E-10 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 17 | -3.775107E-04 | 2.767968E-06 | 1.05082E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26 | mm | 0.104 | printed | lens table of Fifth Numerical Embodiment in text.md |
| f_2 | focal length | position 2 | 39 | mm | 0.156 | printed | lens table of Fifth Numerical Embodiment in text.md |
| f_3 | focal length | position 3 | 50.23 | mm | 0.201 | printed | lens table of Fifth Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Paraxial check: the printed focal length follows only with the power of the diffractive face, so
  its terms count as in the Conventions.
- The last space is not printed. It is the calculated paraxial focus at each setting.
- The table was read by an AI from the text of the patent and traced before it was taken.
