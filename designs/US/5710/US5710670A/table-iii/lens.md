# Zoom lens, 2 elements, 18 to 35 mm, f/8.5 to 11.5

- lens: US5710670A/table-iii
- source: US5710670A
- example: Table III in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18 to 35
- f_number: 8.5 to 11.5
- half_field_deg: 50.25 to 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 2
elements and 2 aspheric surfaces. The focal length is 18 to 35 mm at f/8.5 to 11.5, with a half
field of 50.25 to 31.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 |
|---|---|---|---|---|---|
| 1 | 18 | 8.5 | 50.25 | 11.801 | 20.8 |
| 2 | 23.83 | 10.02 | 42.25 | 6.868 | 24.15 |
| 3 | 35 | 11.5 | 31.7 | 2.003 | 30.59 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.4 | 1.5 | 1.49116 / 57.6 | element 1 |
| 2 | 9.808 | d2 | air |  |
| 3 | 4.554 | 3.866 | 1.49116 / 57.6 | element 2, asphere |
| 4 | 9.138 | d4 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.27841 | -9.1474E-04 | 1.4263E-04 | -1.8187E-05 | 7.3193E-07 |
| 4 | 4.63573 | -2.8051E-04 | 2.0679E-03 | -1.1558E-03 | 2.4183E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18 | mm | 0.072 | printed | Table III in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.8 | mm | 0.05 | printed | Table III in text.md |
| f_2 | focal length | position 2 | 23.83 | mm | 0.0953 | printed | Table III in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.15 | mm | 0.05 | printed | Table III in text.md |
| f_3 | focal length | position 3 | 35 | mm | 0.14 | printed | Table III in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 30.59 | mm | 0.05 | printed | Table III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent places the stop about 0.7 mm behind the last lens surface.
- The lens forms its image on a curved surface with a radius of -400 mm (concave toward the lens);
  the film is bent.
- The table was read by an AI from the text of the patent and traced before it was taken.
