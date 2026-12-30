# Retrofocus wide-angle lens, 11 elements, 17.3 mm, f/2.8

- lens: US4310222A/embodiment-8
- source: US4310222A
- example: the 8. embodiment in text.md
- type: retrofocus wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.3
- f_number: 2.8
- half_field_deg: 51.35
- wavelength_um: 0.5876
- reading: AI

## Description

A retrofocus wide-angle lens by Canon Kabushiki Kaisha from the patent "Retro-focus type wide angle
lens". It has 11 elements and 1 aspheric surface. The focal length is 17.3 mm at f/2.8, with a half
field of 51.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: between surfaces 12 and 13, in the middle of the space. Its exact place is not given.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.43 | 2.5 | 1.6968 / 55.5 | element 1 |
| 2 | 17.531 | 6.8 | air |  |
| 3 | 35.8 | 5.3 | 1.493 / 54.2 | element 2, asphere |
| 4 | 36.5 | 0.15 | air |  |
| 5 | 21.591 | 1.5 | 1.6968 / 55.5 | element 3 |
| 6 | 10.2174 | 6 | air |  |
| 7 | 300 | 8 | 1.60342 / 38 | element 4 |
| 8 | -46.177 | 1.5 | air |  |
| 9 | 124.799 | 7 | 1.60342 / 38 | element 5 |
| 10 | -14.3706 | 1.1 | air |  |
| 11 | -13.0615 | 1 | 1.6968 / 55.5 | element 6 |
| 12 | -36.637 | 2.3 | air |  |
| 13 | 67.788 | 3.7 | 1.6968 / 30.1 | element 7 |
| 14 | -129.82 | 1 | 1.66672 / 48.3 | element 8 |
| 15 | 55.651 | 1.2 | air |  |
| 16 | -51.303 | 1 | 1.92286 / 21.3 | element 9 |
| 17 | 29.3603 | 4.5 | 1.48749 / 70.1 | element 10 |
| 18 | -15.9063 | 0.15 | air |  |
| 19 | -340.986 | 3.2 | 1.7725 / 49.6 | element 11 |
| 20 | -23.448 | 36.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.51989E-05 | 2.25528E-08 | -2.51574E-11 | 3.21205E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.3 | mm | 0.0692 | printed | the 8. embodiment in text.md |
| bf | paraxial focus from the last surface |  | 36.2 | mm | 0.1038 | printed | the 8. embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms B, C, D and E are taken as those of the powers 4, 6, 8 and 10; A is 0.
- The text puts the diaphragm between the two halves of the rear group.
- The table was read by an AI from the text of the patent and traced before it was taken.
