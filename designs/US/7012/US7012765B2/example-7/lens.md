# Camera lens, 4 elements, 5.5 mm, f/2.88

- lens: US7012765B2/example-7
- source: US7012765B2
- example: Example 7, table 7 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.5
- f_number: 2.88
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens and image pickup
device". It has 4 elements and 8 aspheric surfaces. The focal length is 5.5 mm at f/2.88, with a
half field of 32 degrees.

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
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.477 | 1.1 | 1.5318 / 56 | element 1, asphere |
| 2 | 11.243 | 0.19 | air | asphere |
| 3 | infinity | 0.74 | air | stop |
| 4 | -2.18 | 0.68 | 1.583 / 30 | element 2, asphere |
| 5 | -7.412 | 0.2 | air | asphere |
| 6 | -9.67 | 1.54 | 1.5318 / 56 | element 3, asphere |
| 7 | -1.437 | 0.1 | air | asphere |
| 8 | 4.144 | 0.88 | 1.5318 / 56 | element 4, asphere |
| 9 | 1.52 | 0.8 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.1 | plate |
| 11 | infinity | 0.2 | air |  |
| 12 | infinity | 0.3 | 1.51633 / 64.1 | plate |
| 13 | infinity | 1.071863 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.24767 | 4.8349E-03 | 3.3192E-03 | -1.2695E-03 | 0 | 0 |
| 2 | 96.745 | -8.5463E-03 | -4.6499E-03 | -7.7898E-03 | 0 | 0 |
| 4 | 2.4215 | 7.9705E-03 | -1.1964E-02 | 2.1808E-02 | 0 | 0 |
| 5 | 18 | 0 | 0 | 0 | 0 | 0 |
| 6 | 15.813 | 0 | 0 | 0 | 0 | 0 |
| 7 | -3.1703 | -3.8056E-02 | 7.6087E-03 | -1.1375E-03 | 2.2891E-04 | -1.2656E-05 |
| 8 | -4.8111 | -2.9258E-02 | 5.9602E-03 | -5.6381E-04 | 2.7513E-05 | -5.1591E-07 |
| 9 | -5.2861 | -2.1571E-02 | 2.3485E-03 | -1.8673E-04 | 1.0756E-05 | -2.2792E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.5 | mm | 0.022 | printed | Example 7, table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not number the stop. It is surface 3 here, and surface 3 of the patent is surface
  4.
- The table was read by an AI from the text of the patent and traced before it was taken.
