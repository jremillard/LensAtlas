# Retrofocus wide-angle lens, 12 elements, 5.52 mm, f/1.6

- lens: US4310222A/embodiment-6
- source: US4310222A
- example: the 6. embodiment in text.md
- type: retrofocus wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.52
- f_number: 1.6
- half_field_deg: 49.9
- wavelength_um: 0.5876
- reading: AI

## Description

A retrofocus wide-angle lens by Canon Kabushiki Kaisha from the patent "Retro-focus type wide angle
lens". It has 12 elements and 1 aspheric surface. The focal length is 5.52 mm at f/1.6, with a half
field of 49.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: between surfaces 14 and 15, in the middle of the space. Its exact place is not given.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.3142 | 2.3 | 1.6968 / 55.5 | element 1 |
| 2 | 14.9039 | 4.613 | air |  |
| 3 | 46.113 | 4 | 1.60311 / 60.7 | element 2, asphere |
| 4 | 46.113 | 1 | air |  |
| 5 | 21.4146 | 1 | 1.6968 / 55.5 | element 3 |
| 6 | 8.4483 | 5.667 | air |  |
| 7 | 577.663 | 1.5 | 1.6968 / 55.5 | element 4 |
| 8 | 7.603 | 9.482 | 1.60342 / 38 | element 5 |
| 9 | -220.61 | 1.3 | air |  |
| 10 | 30.088 | 6.54 | 1.60342 / 38 | element 6 |
| 11 | -13.4264 | 1 | 1.6968 / 55.5 | element 7 |
| 12 | -16.0569 | 1.672 | air |  |
| 13 | -10.9266 | 1 | 1.7725 / 49.6 | element 8 |
| 14 | -18.0916 | 1.7 | air |  |
| 15 | 131.185 | 5.98 | 1.59551 / 39.2 | element 9 |
| 16 | 35.313 | 0.92 | air |  |
| 17 | -488.534 | 0.7 | 1.92286 / 21.3 | element 10 |
| 18 | 16.7051 | 3.605 | 1.48749 / 70.1 | element 11 |
| 19 | -11.9702 | 0.15 | air |  |
| 20 | 23.5131 | 2.961 | 1.7725 / 49.6 | element 12 |
| 21 | -31.1174 | 17.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.099E-04 | -1.747E-07 | -1.411E-11 | 6.88E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.52 | mm | 0.0221 | printed | the 6. embodiment in text.md |
| bf | paraxial focus from the last surface |  | 17.4 | mm | 0.03312 | printed | the 6. embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms B, C, D and E are taken as those of the powers 4, 6, 8 and 10; A is 0.
- The text puts the diaphragm between the two halves of the rear group.
- The table was read by an AI from the text of the patent and traced before it was taken.
