# Camera lens, 7 elements, 4.84 mm

- lens: US9507127B2/example-20
- source: US9507127B2
- example: Example 20, TABLE-US-00020 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.84
- f_number: 1.6
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 7 aspheric surfaces. The focal length is 4.84 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.0256 | 0.8999 | 1.5891 / 61.1 | element 1 |
| 2 | 3.867 | 2.8 | air |  |
| 3 | -32.178 | 3.5 | 1.9037 / 31.3 | element 2 |
| 4 | -10.9554 | 0.2497 | air |  |
| 5 | 17.1151 | 1.9999 | 1.5316 / 55.5 | element 3, asphere |
| 6 | -25.1569 | 0.2 | air | asphere |
| 7 | infinity | 0.7 | air | stop |
| 8 | -7.7971 | 0.7999 | 1.6335 / 23.6 | element 4, asphere |
| 9 | -536.5356 | 0.6 | air | asphere |
| 10 | -106.2558 | 2.8 | 1.5316 / 55.5 | element 5, asphere |
| 11 | -7.4427 | 0.1072 | air | asphere |
| 12 | 6.1027 | 3.75 | 1.618 / 63.3 | element 6 |
| 13 | -8.6584 | 1 | air |  |
| 14 | -5.2196 | 0.9001 | 1.6335 / 23.6 | element 7, asphere |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.84152 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | -0.34462056 | -9.4982896E-04 | 7.3370186E-06 | -4.6366274E-06 | -5.965792E-08 | 2.6727599E-09 | 1.4224882E-09 | 6.6830954E-10 |
| 6 | 1.9217835 | -1.5825758E-03 | -1.3901547E-04 | 1.1037934E-06 | 4.1862361E-07 | 8.9163299E-08 | 8.2948273E-09 | -1.6527371E-09 |
| 8 | -0.87617643 | 3.0935388E-03 | -2.7578617E-04 | 1.0001355E-05 | 1.341777E-06 | 9.028515E-08 | -2.2851833E-08 | -1.1607085E-09 |
| 9 | -1 | 5.8519061E-03 | 1.9222635E-04 | 2.3597332E-06 | 3.0823379E-07 | -2.5862029E-08 | -8.9584528E-09 | 1.9730039E-10 |
| 10 | 0 | 2.5285475E-03 | 2.427812E-04 | -1.56391E-05 | -6.0549562E-07 | -2.3912237E-08 | 1.0078361E-09 | -3.9629221E-11 |
| 11 | -1.18065972 | -4.8431734E-04 | -3.6703756E-05 | -2.6861119E-06 | -6.1418574E-08 | -2.7040367E-09 | -9.916536E-10 | -4.5746297E-11 |
| 14 | -4.165964 | -5.6762667E-03 | -4.1750028E-06 | 9.4533459E-07 | -3.3335258E-07 | 6.6636441E-08 | 2.0591925E-08 | -2.9933178E-09 |

| surface | A10 | A11 |
|---|---|---|
| 5 | -4.8396211E-11 | -5.0004644E-13 |
| 6 | -7.1114552E-11 | 9.4350576E-12 |
| 8 | 4.7500986E-10 | -4.2941805E-11 |
| 9 | -2.9940575E-11 | -8.2328969E-12 |
| 10 | 7.7669354E-11 | -2.6311013E-12 |
| 11 | -1.5231667E-12 | 1.3775269E-12 |
| 14 | 7.3823572E-11 | 4.7819339E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.84 | mm | 0.0194 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
