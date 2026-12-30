# Zoom lens for a digital camera, 5.98-17.3 mm, embodiment 2, example 1

- lens: US6853498B2/embodiment-2-example-1
- source: US6853498B2
- example: Embodiment 2, example 1 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.98 to 17.3
- f_number: 2.83 to 5.34
- half_field_deg: 32.05 to 11.86
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Zoom lens". It has 6 elements and 4
aspheric surfaces. The focal length is 5.98 to 17.3 mm at f/2.83 to 5.34, with a half field of 32.05
to 11.86 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 5.98 | 2.83 | 32.05 | 15.444 | 5.441 | 3.169 | 0.999755 |
| 2 | 11.26 | 4.04 | 17.95 | 6.362 | 12.869 | 1.869 | 0.999755 |
| 3 | 17.3 | 5.34 | 11.86 | 1.9 | 19.158 | 1.869 | 0.999755 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.956 | 1.37 | 1.8061 / 40.74 | element 1, asphere |
| 2 | 6.093 | 1.69 | air | asphere |
| 3 | 11.568 | 2.25 | 1.8052 / 25.46 | element 2 |
| 4 | -187.804 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 4.476 | 2.23 | 1.6935 / 53.2 | element 3, asphere |
| 7 | -20.538 | 0.08 | air | asphere |
| 8 | 8.918 | 0.81 | 1.8467 / 23.78 | element 4 |
| 9 | 3.251 | d9 | air |  |
| 10 | 19.458 | 1.85 | 1.5168 / 64.2 | element 5 |
| 11 | -19.458 | d11 | air |  |
| 12 | infinity | 2 | 1.5168 / 64.2 | element 6 |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.42744E-04 | -9.00935E-06 | 1.48469E-07 | -8.02789E-10 |
| 2 | -0.685315 | 1.82868E-04 | -6.36049E-06 | -1.20351E-07 | 6.01128E-09 |
| 6 | -1.354706 | 8.17882E-04 | -6.56492E-05 | 7.25773E-06 | -9.33695E-07 |
| 7 | -21.516673 | 8.94502E-05 | -6.59099E-05 | 2.36769E-06 | -6.44861E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.98 | mm | 0.0239 | printed | Embodiment 2, example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.999755 | mm | 0.05 | printed | Embodiment 2, example 1 in text.md |
| f_2 | focal length | position 2 | 11.26 | mm | 0.045 | printed | Embodiment 2, example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.999755 | mm | 0.05 | printed | Embodiment 2, example 1 in text.md |
| f_3 | focal length | position 3 | 17.3 | mm | 0.0692 | printed | Embodiment 2, example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.999755 | mm | 0.05 | printed | Embodiment 2, example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
