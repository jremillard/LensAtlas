# Camera lens with inner focusing, 29.1 mm, f/3.6

- lens: US8605363B2/example-1
- source: US8605363B2
- example: Example 1, in text.md
- type: camera lens, prime
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 29.1 to 20.6
- f_number: 3.6 to 4.23
- half_field_deg: 24.45 to None
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Sony. To focus, only one small lens group in the middle moves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d11 | d14 |
|---|---|---|---|---|---|---|
| 1 | infinity | 29.1 | 3.6 | 24.45 | 1.51 | 12.43 |
| 2 | 23.564 | 20.6 | 4.23 | not given | 7.57 | 6.36 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.294 | 0.7 | 1.61800 / 63.4 | element 1 |
| 2 | 8.281 | 0.2 | 1.53610 / 41.2 | element 2 |
| 3 | 7.498 | 3 | air | asphere |
| 4 | 16.94 | 2.68 | 1.64769 / 33.8 | element 3 |
| 5 | -57.578 | 4.9 | air |  |
| 6 | infinity | 5.8 | air | stop |
| 7 | -700 | 0.7 | 1.75520 / 27.5 | element 4 |
| 8 | 16.807 | 2.9 | 1.49700 / 81.6 | element 5 |
| 9 | -50.056 | 0.5 | air |  |
| 10 | 21.061 | 3.87 | 1.59201 / 67.0 | element 6, asphere |
| 11 | -14.209 | d11 | air | asphere |
| 12 | -46.085 | 0.7 | 1.48749 / 70.4 | element 7 |
| 13 | 13.045 | 0.2 | 1.53610 / 41.2 | element 8 |
| 14 | 11.339 | d14 | air | asphere |
| 15 | 37.899 | 3.92 | 1.53172 / 48.8 | element 9 |
| 16 | -81.945 | 27.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.8909E-04 | -2.41E-06 | -4.47E-08 | -4.27E-10 |
| 10 | 0 | -5.7937E-05 | 1.0969E-06 | -2.7388E-08 | 3.8051E-10 |
| 11 | 0 | 5.1068E-05 | 1.2754E-06 | -3.1751E-08 | 4.214E-10 |
| 14 | 0 | -6.9421E-05 | -3.4378E-07 | -6.9182E-09 | 6.8268E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.1 | mm | 0.116 | printed | the table of Example 1 |
| f_2 | focal length | position 2 | 20.6 | mm | 0.0824 | printed | the table of Example 1 |
| bf_1 | paraxial image distance from the last surface | position 1 | 27.3 | mm | 0.109 | printed | the table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the spaces for focusing on near objects, but not the object distances. They are
  calculated so that the image stays in its place.
- The table was read by an AI from the text of the patent and traced before it was taken.
