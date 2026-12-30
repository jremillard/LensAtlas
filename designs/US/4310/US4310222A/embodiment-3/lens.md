# Retrofocus wide-angle lens, 15 elements, 14.2 mm, f/2.8

- lens: US4310222A/embodiment-3
- source: US4310222A
- example: the 3. embodiment in text.md
- type: retrofocus wide-angle lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.2
- f_number: 2.8
- half_field_deg: 57
- wavelength_um: 0.5876
- reading: AI

## Description

A retrofocus wide-angle lens by Canon Kabushiki Kaisha from the patent "Retro-focus type wide angle
lens". It has 15 elements and 1 aspheric surface. The focal length is 14.2 mm at f/2.8, with a half
field of 57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: between surfaces 18 and 19, in the middle of the space. Its exact place is not given.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.022 | 3.1 | 1.6968 / 55.5 | element 1 |
| 2 | 25.486 | 11.61 | air |  |
| 3 | 59.586 | 5.8 | 1.60311 / 60.7 | element 2, asphere |
| 4 | 53.247 | 0.15 | air |  |
| 5 | 31.755 | 1.7 | 1.6968 / 55.5 | element 3 |
| 6 | 16.408 | 5.63 | air |  |
| 7 | 32.689 | 1.3 | 1.7725 / 49.7 | element 4 |
| 8 | 16.569 | 5.98 | air |  |
| 9 | 327.3 | 1.5 | 1.6968 / 55.5 | element 5 |
| 10 | 13.739 | 10.42 | 1.60342 / 38 | element 6 |
| 11 | -62.67 | 2.2 | air |  |
| 12 | infinity | 1.8 | 1.51633 / 64.1 | element 7 |
| 13 | infinity | 0.8 | air |  |
| 14 | 50.943 | 6.24 | 1.51118 / 51 | element 8 |
| 15 | -12.241 | 1 | 1.6968 / 55.5 | element 9 |
| 16 | -14.812 | 1.14 | air |  |
| 17 | -13.815 | 0.9 | 1.7725 / 49.7 | element 10 |
| 18 | -26.056 | 1.7 | air |  |
| 19 | 122.96 | 9.74 | 1.69895 / 30.1 | element 11 |
| 20 | -17.987 | 2.15 | 1.59551 / 39.2 | element 12 |
| 21 | 56.343 | 0.68 | air |  |
| 22 | -160.37 | 0.8 | 1.92286 / 21.3 | element 13 |
| 23 | 28.576 | 4.77 | 1.48749 / 70.1 | element 14 |
| 24 | -17.792 | 0.15 | air |  |
| 25 | 219.82 | 2.75 | 1.7725 / 49.7 | element 15 |
| 26 | -42.458 | 36.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 9.452E-06 | 2.539E-09 | -1.049E-11 | 2.118E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.2 | mm | 0.0568 | printed | the 3. embodiment in text.md |
| bf | paraxial focus from the last surface |  | 36.3 | mm | 0.0852 | printed | the 3. embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms B, C, D and E are taken as those of the powers 4, 6, 8 and 10; A is 0.
- The text puts the diaphragm between the two halves of the rear group.
- The table was read by an AI from the text of the patent and traced before it was taken.
