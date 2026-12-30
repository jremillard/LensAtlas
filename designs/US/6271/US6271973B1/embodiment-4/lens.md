# Zoom lens, 7 elements, 39.9 to 142.5033 mm, f/5.9 to 12.01

- lens: US6271973B1/embodiment-4
- source: US6271973B1
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.9 to 142.5033
- f_number: 5.9 to 12.01
- half_field_deg: 27.65 to 9.44
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 7
elements and 4 aspheric surfaces. The focal length is 39.9 to 142.5033 mm at f/5.9 to 12.01, with a
half field of 27.65 to 9.44 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.9 | 5.9 | 27.65 | 1.3 | 15.7443 | 10.2586 |
| 2 | 78.7326 | 9.34 | 14.995 | 6.5074 | 6.9569 | 36.678 |
| 3 | 142.5033 | 12.01 | 9.44 | 14.8317 | 0.8 | 71.02 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.8698 | 3.1 | 1.497 / 81.61 | element 1 |
| 2 | -40.0414 | 0.8 | 1.64769 / 33.84 | element 2 |
| 3 | -93.7341 | d3 | air |  |
| 4 | -17.0426 | 0.8 | 1.83481 / 42.72 | element 3 |
| 5 | 92.843 | 3 | 1.56732 / 42.85 | element 4 |
| 6 | -25.6159 | 5 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 38.6993 | 2.15 | 1.5145 / 63.05 | element 5, asphere |
| 9 | -18.4256 | d9 | air | asphere |
| 10 | 1263.7879 | 2.5 | 1.68893 / 31.16 | element 6, asphere |
| 11 | -38.0314 | 4 | air | asphere |
| 12 | -11.8899 | 1 | 1.8155 / 44.54 | element 7 |
| 13 | -1902.7573 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 1.5351 | 3.3673E-05 | 1.2901E-06 | -4.2454E-08 | 8.5829E-10 |
| 9 | -1.0338 | 4.9416E-05 | 1.8617E-06 | -7.7015E-08 | 1.5279E-09 |
| 10 | 10 | 1.9481E-05 | 1.1381E-06 | -2.1373E-08 | 1.0299E-10 |
| 11 | 0.1282 | -3.8424E-05 | 1.2406E-06 | -2.3479E-08 | 8.1913E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.9 | mm | 0.16 | printed | Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.2586 | mm | 0.2394 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 78.7326 | mm | 0.315 | printed | Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 36.678 | mm | 0.4723956 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 142.5033 | mm | 0.57 | printed | Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 71.02 | mm | 0.8550198 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The third printed position (96.9062 mm, spaces 9.0458 and 2.8448, image distance 47.4504) is left
  out: with the printed space 9 the focal length is 131 mm. The space has to be about 4.779; the
  printed digits cannot be told from the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
