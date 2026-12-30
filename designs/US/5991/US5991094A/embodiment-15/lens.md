# Camera lens, 3 elements, 36 to 58.5 mm, f/5.8 to 9.12

- lens: US5991094A/embodiment-15
- source: US5991094A
- example: TABLE 19 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 58.5
- f_number: 5.8 to 9.12
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Co., Ltd. from the patent "Zoom lens system for a lens shutter camera". It
has 3 elements and 4 aspheric surfaces. The focal length is 36 to 58.5 mm at f/5.8 to 9.12. The
table gives 3 positions.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d7 |
|---|---|---|---|---|
| 1 | 36 | 5.8 | 14.798 | 13.69222 |
| 2 | 45.9 | 6.87 | 11.379 | 24.52977 |
| 3 | 58.5 | 9.12 | 8.7 | 38.33058 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.867 | 1.6 | 1.62017 / 24.01 | element 1, asphere |
| 2 | 9.598 | 3.2 | air | asphere |
| 3 | -120.44 | 3.41 | 1.5251 / 56.38 | element 2 |
| 4 | -7.911 | 1.533 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -11.896 | 1 | 1.5251 / 56.38 | element 3, asphere |
| 7 | -130.746 | d7 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.8927E-04 | 1.1393E-06 | -1.4705E-07 | -1.089E-10 | 4.7116E-11 | -1.9103E-11 |
| 2 | 0 | -5.5901E-04 | 4.5074E-06 | 4.1561E-08 | -4.7538E-10 | -1.0504E-10 | 0 |
| 6 | 0 | 4.771E-04 | -1.1552E-05 | 4.0407E-07 | -1.4217E-08 | 2.3489E-10 | -1.3333E-12 |
| 7 | 0 | 2.787E-04 | -4.2449E-06 | 3.7276E-10 | 2.0256E-10 | 1.6134E-12 | -1.7528E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.06 | printed | TABLE 19 in text.md |
| f_2 | focal length | position 2 | 45.9 | mm | 0.06 | printed | TABLE 19 in text.md |
| f_3 | focal length | position 3 | 58.5 | mm | 0.06 | printed | TABLE 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic value ε is printed as 0.10000 x 10, which is 1: a plain sphere plus the printed terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
