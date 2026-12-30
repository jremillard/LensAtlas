# Camera lens, 6 elements, 15.44 mm, f/3.5

- lens: US12345857B2/example-3
- source: US12345857B2
- example: Example 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.44
- f_number: 3.5
- half_field_deg: 27.07
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon from a patent on optical systems. It has 6 elements and 6 aspheric surfaces.
The focal length is 15.44 mm at f/3.5, with a half field of 27.07 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.07 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.027 | 0.92 | 1.91082 / 35.3 | element 1 |
| 2 | 13.112 | 0.91 | air |  |
| 3 | infinity | 0.39 | air |  |
| 4 | 6.564 | 0.64 | 1.7725 / 49.6 | element 2 |
| 5 | 276.886 | 0.18 | air |  |
| 6 | 276.886 | 0.22 | 1.8081 / 22.8 | element 3 |
| 7 | 4.087 | 1.82 | air |  |
| 8 | -12.997 | 0.85 | 1.6356 / 23.9 | element 4, asphere |
| 9 | -25.539 | 0.57 | air | asphere |
| 10 | -5.176 | 1.28 | 1.6707 / 19.3 | element 5, asphere |
| 11 | -4.825 | 0.36 | air | asphere |
| 12 | 10.575 | 1.82 | 1.535 / 56 | element 6, asphere |
| 13 | 41.456 | 8.03 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 8 | 0 | -8.23905E-03 | -1.85106E-04 | -2.80429E-04 | 1.33504E-04 | -1.72217E-05 | 0 |
| 9 | 0 | -5.05212E-03 | -3.363E-04 | 6.08201E-05 | 9.33005E-07 | -6.60549E-07 | 0 |
| 10 | 0 | 8.48361E-03 | -2.49024E-04 | -2.47053E-06 | 8.63458E-07 | -2.45232E-08 | 0 |
| 11 | 0 | 3.76269E-03 | 1.03039E-04 | -2.36342E-06 | -3.45118E-08 | 5.29686E-09 | 0 |
| 12 | 0 | -3.6735E-03 | 1.30651E-04 | -1.97917E-06 | 1.19013E-08 | 8.59667E-10 | -1.37275E-11 |
| 13 | 0 | -2.93441E-03 | 6.87192E-05 | -7.91416E-07 | -3.13873E-08 | 1.57545E-09 | 7.8347E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.44 | mm | 0.0618 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 8.03 | mm | 0.032 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
