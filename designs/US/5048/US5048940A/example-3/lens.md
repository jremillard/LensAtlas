# Projection television lens with liquid cooling, 102.7 mm F/1.1, example 3

- lens: US5048940A/example-3
- source: US5048940A
- example: Example 3, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 102.7
- f_number: 1.1
- half_field_deg: 26.7
- magnification: -0.13423
- wavelength_um: 0.543
- reading: AI

## Description

A lens that throws the picture of a cathode ray tube on a big screen, by Konica. The last lens
touches the liquid that cools the tube, so there is no air between them. Plastic lenses with
aspheres correct the large field.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 911.7054 from surface 1.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.7 degrees.
- Image: surface 15, sphere with the radius -907.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.179 | 12 | 1.49425/55 | asphere |
| 2 | 392.374 | 12.9 | air | asphere |
| 3 | -8506.997 | 3.5 | 1.59061/30 | asphere |
| 4 | 90.346 | 1.5 | air | asphere |
| 5 | 115.583 | 15 | 1.51841/64.1 |  |
| 6 | -1418.18 | 18.01 | air |  |
| 7 | 80.961 | 37 | 1.59162/61.2 |  |
| 8 | -94.837 | 3 | 1.62444/36.3 |  |
| 9 | -245.336 | 11.18 | air |  |
| 10 | 259.737 | 5 | 1.49425/55 | asphere |
| 11 | 812.426 | 48.87 | air | asphere |
| 12 | -57.855 | 4 | 1.62444/36.3 |  |
| 13 | infinity | 10.99 | 1.41000 | cooling liquid |
| 14 | infinity | 12.34 | 1.54230 | face plate of the tube |
| 15 | -907 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.1595 | -3.5008E-07 | 9.52302E-12 | -3.82344E-14 | -3.43237E-19 |
| 2 | 42.887 | 2.29946E-07 | -2.1284E-11 | -1.3996E-14 | -1.45713E-17 |
| 3 | 100 | -1.02834E-07 | -1.92001E-11 | -4.82562E-15 | -1.02498E-17 |
| 4 | -4.4996 | 5.38314E-08 | -6.59256E-11 | -2.59921E-14 | 6.09286E-18 |
| 10 | 0.7944 | -4.74015E-07 | -1.11628E-09 | -1.88371E-14 | 1.28497E-16 |
| 11 | 2.2086 | 2.19364E-07 | -1.21134E-09 | 1.67684E-13 | 7.7682E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102.7 | mm | 0.411 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. Its distance is calculated from the printed magnification 7.45; the
  picture then lies 12.69 behind the last surface, the patent prints 12.34 (this lens is so fast and
  the liquid so thick that the best focus is not the paraxial one).
- The picture tube has a curved phosphor: the last printed surface (15) is the image surface with
  the radius -907.
- Wavelength: the index column is headed n543, the green light of the tube.
- The table was read by an AI from the text of the patent and traced before it was taken.
