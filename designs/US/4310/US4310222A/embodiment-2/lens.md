# Retrofocus wide-angle lens, 14 elements, 14.2 mm, f/2.8

- lens: US4310222A/embodiment-2
- source: US4310222A
- example: the 2. embodiment in text.md
- type: retrofocus wide-angle lens
- elements: 14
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
lens". It has 14 elements and 1 aspheric surface. The focal length is 14.2 mm at f/2.8, with a half
field of 57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: between surfaces 17 and 18, in the middle of the space. Its exact place is not given.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.794 | 3.1 | 1.72 / 50.2 | element 1 |
| 2 | 24.997 | 12.41 | air |  |
| 3 | 58.28 | 5.02 | 1.6031 / 60.7 | element 2, asphere |
| 4 | 46.009 | 0.15 | air |  |
| 5 | 33.022 | 1.7 | 1.6968 / 55.5 | element 3 |
| 6 | 17.647 | 5.39 | air |  |
| 7 | 32.787 | 1.3 | 1.7725 / 49.7 | element 4 |
| 8 | 17.218 | 6.32 | air |  |
| 9 | 266.96 | 1.5 | 1.6968 / 55.5 | element 5 |
| 10 | 13.984 | 12.08 | 1.60342 / 38 | element 6 |
| 11 | -43.016 | 2.2 | air |  |
| 12 | infinity | 1.8 | 1.51633 / 64.1 | element 7 |
| 13 | infinity | 0.8 | air |  |
| 14 | 74.564 | 7.84 | 1.51118 / 51 | element 8 |
| 15 | -14.201 | 0.94 | air |  |
| 16 | -12.614 | 0.9 | 1.7725 / 49.7 | element 9 |
| 17 | -26.958 | 1.7 | air |  |
| 18 | 129.909 | 2 | 1.64769 / 33.8 | element 10 |
| 19 | 12.278 | 6.9 | 1.69895 / 30.1 | element 11 |
| 20 | 50.377 | 0.83 | air |  |
| 21 | -80.749 | 0.8 | 1.84666 / 23.9 | element 12 |
| 22 | 28.151 | 4.4 | 1.48749 / 70.1 | element 13 |
| 23 | -15.466 | 0.15 | air |  |
| 24 | 493.467 | 2.85 | 1.7725 / 49.7 | element 14 |
| 25 | -33.952 | 36.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 9.556E-06 | 2.591E-09 | -1.015E-11 | 2.128E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.2 | mm | 0.0568 | printed | the 2. embodiment in text.md |
| bf | paraxial focus from the last surface |  | 36.3 | mm | 0.0852 | printed | the 2. embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms B, C, D and E are taken as those of the powers 4, 6, 8 and 10; A is 0.
- The radius of R16 is printed as 12.614. Used here: -12.614. With it the focal length is 14.28 and
  the image distance 36.3 as printed; without it 4.5. The text calls this lens concave to the
  object.
- The text puts the diaphragm between the two halves of the rear group.
- The table was read by an AI from the text of the patent and traced before it was taken.
