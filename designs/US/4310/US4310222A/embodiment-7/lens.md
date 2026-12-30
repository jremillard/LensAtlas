# Retrofocus wide-angle lens, 15 elements, 14.2 mm, f/2.8

- lens: US4310222A/embodiment-7
- source: US4310222A
- example: the 7. embodiment in text.md
- type: retrofocus wide-angle lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.2
- f_number: 2.8
- half_field_deg: 56.7
- wavelength_um: 0.5876
- reading: AI

## Description

A retrofocus wide-angle lens by Canon Kabushiki Kaisha from the patent "Retro-focus type wide angle
lens". It has 15 elements and 1 aspheric surface. The focal length is 14.2 mm at f/2.8, with a half
field of 56.7 degrees.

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
- Half field: 56.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.889 | 3.1 | 1.6968 / 55.5 | element 1 |
| 2 | 26.161 | 11.55 | air |  |
| 3 | 61.567 | 5.83 | 1.493 / 54.2 | element 2, asphere |
| 4 | 57.577 | 0.15 | air |  |
| 5 | 30.956 | 1.7 | 1.6968 / 55.5 | element 3 |
| 6 | 16.443 | 5.75 | air |  |
| 7 | 32.978 | 1.3 | 1.7725 / 49.6 | element 4 |
| 8 | 16.486 | 5.95 | air |  |
| 9 | 357.247 | 1.5 | 1.6968 / 55.5 | element 5 |
| 10 | 12.444 | 10.4 | 1.60342 / 38 | element 6 |
| 11 | -55.993 | 2.53 | air |  |
| 12 | infinity | 1.8 | 1.51633 / 64.1 | element 7 |
| 13 | infinity | 0.7 | air |  |
| 14 | 49.441 | 5.6 | 1.51742 / 52.3 | element 8 |
| 15 | -12.228 | 1.5 | 1.6968 / 55.5 | element 9 |
| 16 | -14.588 | 1.08 | air |  |
| 17 | -13.862 | 0.9 | 1.7725 / 49.6 | element 10 |
| 18 | -25.881 | 1.7 | air |  |
| 19 | 136.4 | 9.65 | 1.68893 / 31.1 | element 11 |
| 20 | -21.198 | 1.9 | 1.59551 / 39.2 | element 12 |
| 21 | 54.226 | 0.69 | air |  |
| 22 | -160.011 | 0.8 | 1.92286 / 21.3 | element 13 |
| 23 | 28.566 | 5.53 | 1.48749 / 70.1 | element 14 |
| 24 | -17.829 | 0.1 | air |  |
| 25 | 277.71 | 2.63 | 1.804 / 46.6 | element 15 |
| 26 | -43.605 | 36.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.07336E-05 | 5.38038E-09 | -1.98246E-11 | 3.65339E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.2 | mm | 0.0568 | printed | the 7. embodiment in text.md |
| bf | paraxial focus from the last surface |  | 36.1 | mm | 0.0852 | printed | the 7. embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms B, C, D and E are taken as those of the powers 4, 6, 8 and 10; A is 0.
- The text puts the diaphragm between the two halves of the rear group.
- The table was read by an AI from the text of the patent and traced before it was taken.
