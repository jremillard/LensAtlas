# Retrofocus wide-angle lens, 11 elements, 5.52 mm, f/1.6

- lens: US4310222A/embodiment-5
- source: US4310222A
- example: the 5. embodiment in text.md
- type: retrofocus wide-angle lens
- elements: 11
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
lens". It has 11 elements and 1 aspheric surface. The focal length is 5.52 mm at f/1.6, with a half
field of 49.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: between surfaces 13 and 14, in the middle of the space. Its exact place is not given.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.0189 | 2.3 | 1.6968 / 55.5 | element 1 |
| 2 | 15.0921 | 4.48 | air |  |
| 3 | 47.2056 | 4 | 1.60311 / 60.7 | element 2, asphere |
| 4 | 47.2056 | 1 | air |  |
| 5 | 21.34 | 1 | 1.6968 / 55.5 | element 3 |
| 6 | 8.3649 | 5.685 | air |  |
| 7 | 514.905 | 1.5 | 1.6968 / 55.5 | element 4 |
| 8 | 7.745 | 9.46 | 1.60342 / 38 | element 5 |
| 9 | -139.463 | 1.3 | air |  |
| 10 | 33.6069 | 7.295 | 1.60342 / 38 | element 6 |
| 11 | -16.1228 | 1.6 | air |  |
| 12 | -10.9129 | 1 | 1.7725 / 49.6 | element 7 |
| 13 | -18.1377 | 1.7 | air |  |
| 14 | 131.723 | 6.376 | 1.59551 / 39.2 | element 8 |
| 15 | 35.387 | 0.927 | air |  |
| 16 | -489.874 | 0.7 | 1.92286 / 21.3 | element 9 |
| 17 | 16.7027 | 3.684 | 1.48749 / 70.1 | element 10 |
| 18 | -11.9649 | 0.15 | air |  |
| 19 | 23.5946 | 2.925 | 1.7725 / 49.6 | element 11 |
| 20 | -31.1173 | 17.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.111E-04 | -1.823E-07 | -6.583E-11 | 6.906E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.52 | mm | 0.0221 | printed | the 5. embodiment in text.md |
| bf | paraxial focus from the last surface |  | 17.2 | mm | 0.21 | printed | the 5. embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms B, C, D and E are taken as those of the powers 4, 6, 8 and 10; A is 0.
- The radius of R6 is printed as 3.3649. Used here: 8.3649. With it the focal length is 5.52 and the
  image distance 17.2 as printed; without it 2.93 and 20.2. The sixth embodiment has 8.4483 at this
  place.
- The printed image distance 17.2 is 0.2 shorter than the calculated one; the sixth embodiment,
  nearly the same lens, prints 17.4.
- The text puts the diaphragm between the two halves of the rear group.
- The table was read by an AI from the text of the patent and traced before it was taken.
