# Retrofocus wide-angle lens, 10 elements, 17.34 mm, f/2.8

- lens: US4310222A/embodiment-4
- source: US4310222A
- example: the 4. embodiment in text.md
- type: retrofocus wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.34
- f_number: 2.8
- half_field_deg: 52
- wavelength_um: 0.5876
- reading: AI

## Description

A retrofocus wide-angle lens by Canon Kabushiki Kaisha from the patent "Retro-focus type wide angle
lens". It has 10 elements and 1 aspheric surface. The focal length is 17.34 mm at f/2.8, with a half
field of 52 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: between surfaces 10 and 11, in the middle of the space. Its exact place is not given.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 52 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.562 | 2.5 | 1.6968 / 55.5 | element 1 |
| 2 | 18.877 | 6.76 | air |  |
| 3 | 36.009 | 5.31 | 1.60311 / 60.7 | element 2, asphere |
| 4 | 36 | 0.16 | air |  |
| 5 | 26.936 | 1.5 | 1.6968 / 55.7 | element 3 |
| 6 | 10.237 | 7.52 | air |  |
| 7 | 40.279 | 12.62 | 1.60342 / 38 | element 4 |
| 8 | -15.661 | 1.116 | air |  |
| 9 | -13.1 | 1 | 1.7725 / 49.6 | element 5 |
| 10 | -27.485 | 1.7 | air |  |
| 11 | 87.301 | 5.967 | 1.69895 / 30.1 | element 6 |
| 12 | -16.511 | 1 | 1.59551 / 39.2 | element 7 |
| 13 | 123.783 | 1.788 | air |  |
| 14 | -56.858 | 1 | 1.92286 / 21.3 | element 8 |
| 15 | 27.983 | 4 | 1.48749 / 70.1 | element 9 |
| 16 | -15.574 | 0.15 | air |  |
| 17 | 1652.078 | 2.65 | 1.7725 / 49.6 | element 10 |
| 18 | -29.01 | 36.61 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.53E-05 | 1.505E-08 | -2.012E-11 | 2.102E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.34 | mm | 0.0694 | printed | the 4. embodiment in text.md |
| bf | paraxial focus from the last surface |  | 36.61 | mm | 0.10404 | printed | the 4. embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms B, C, D and E are taken as those of the powers 4, 6, 8 and 10; A is 0.
- The text puts the diaphragm between the two halves of the rear group.
- The table was read by an AI from the text of the patent and traced before it was taken.
