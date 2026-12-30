# Camera lens, 14 elements, 34 mm, f/1.46

- lens: US12674961B2/example-2
- source: US12674961B2
- example: Example 2, in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34
- f_number: 1.46
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon from a patent on optical systems. It has 14 elements and 3 aspheric surfaces.
The focal length is 34 mm at f/1.46, with a half field of 30.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 360.451 | 1.9 | 1.583 / 59.38 | element 1 |
| 2 | 32.174 | 11.511 | air | asphere |
| 3 | -30.402 | 1.05 | 1.516 / 64.14 | element 2 |
| 4 | 106.61 | 0.5 | air |  |
| 5 | 75.064 | 11.371 | 1.764 / 48.49 | element 3 |
| 6 | -25.535 | 1.4 | 1.855 / 24.8 | element 4 |
| 7 | -50.76 | 0.2 | air |  |
| 8 | 146.103 | 3.873 | 2.001 / 25.46 | element 5 |
| 9 | -143.19 | 0 | air |  |
| 10 | infinity | 3.8 | air |  |
| 11 | 34.518 | 4.646 | 1.595 / 67.74 | element 6 |
| 12 | 103.07 | 1.5 | air |  |
| 13 | 51.466 | 1.5 | 1.77 / 29.74 | element 7 |
| 14 | 31.46 | 6.316 | air |  |
| 15 | infinity | 11.81 | air |  |
| 16 | -26.046 | 2.759 | 1.497 / 81.54 | element 8 |
| 17 | -20.122 | 1.1 | 1.77 / 29.74 | element 9 |
| 18 | -779.954 | 0.2 | air |  |
| 19 | infinity | 0.558 | air |  |
| 20 | 59.443 | 9.185 | 1.497 / 81.54 | element 10 |
| 21 | -31.899 | 2.186 | air |  |
| 22 | 89.503 | 7.114 | 1.804 / 46.53 | element 11, asphere |
| 23 | -56.118 | 1.5 | air | asphere |
| 24 | 69.336 | 7.684 | 2.001 / 29.13 | element 12 |
| 25 | -58.895 | 1.1 | 1.77 / 29.74 | element 13 |
| 26 | 34.256 | 6.839 | air |  |
| 27 | -83.829 | 1.5 | 1.613 / 44.27 | element 14 |
| 28 | -262.53 | 15.444 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.697231E-06 | -9.598092E-09 | 1.251928E-10 | -6.39375E-13 | 1.679648E-15 | -1.671035E-18 |
| 22 | 0 | -4.587706E-06 | 1.115432E-09 | -8.943226E-12 | -4.870968E-15 | 0 | 0 |
| 23 | 0 | 3.931361E-06 | 1.682398E-09 | -8.682252E-12 | 5.83728E-15 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34 | mm | 0.136 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 15.444 | mm | 0.062 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
