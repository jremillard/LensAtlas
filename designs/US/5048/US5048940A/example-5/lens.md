# Projection television lens with liquid cooling, 112.6 mm F/1.1, example 5

- lens: US5048940A/example-5
- source: US5048940A
- example: Example 5, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 112.6
- f_number: 1.1
- half_field_deg: 26.3
- magnification: -0.11848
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

- Object at a distance of 1084.118 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.3 degrees.
- Image: surface 16, sphere with the radius -350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.086 | 25 | 1.59162/61.2 |  |
| 2 | -987.32 | 1 | air |  |
| 3 | 116.06 | 5 | 1.49425/57.0 | asphere |
| 4 | 102.47 | 13 | air | asphere |
| 5 | -290.41 | 5 | 1.70490/30.1 |  |
| 6 | 156.85 | 21.782 | air |  |
| 7 | 74.87 | 26 | 1.59162/61.2 |  |
| 8 | -101.94 | 5 | 1.62444/36.3 |  |
| 9 | -202.26 | 1 | air |  |
| 10 | infinity | 13.013 | air | stop |
| 11 | 177.93 | 8.8 | 1.49425/57.0 | asphere |
| 12 | -487.45 | 20.455 | air | asphere |
| 13 | -55.328 | 5.5 | 1.62444/36.3 |  |
| 14 | -334.62 | 26 | 1.41651 | cooling liquid |
| 15 | infinity | 14.147 | 1.53980 | face plate of the tube |
| 16 | -350 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.3369E-06 | 8.1842E-10 | -4.5236E-13 | 8.464E-17 |
| 4 | 0 | -1.295E-06 | 1.1607E-09 | -6.4488E-13 | 1.3075E-16 |
| 11 | 0 | -1.9195E-06 | 7.3737E-10 | -1.4862E-12 | 6.6802E-17 |
| 12 | 0 | -1.2723E-06 | -6.5252E-11 | -8.5673E-13 | 3.4802E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 112.6 | mm | 0.45 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints 748.70 for the radius of surface 7. With 74.870 the focal length is
  112.60 as printed; with 748.70 it is 508.
- The object is the screen. Its distance is calculated from the printed magnification 8.44; the
  picture then lies 13.61 behind the last surface, the patent prints 14.147 (this lens is so fast
  and the liquid so thick that the best focus is not the paraxial one).
- The picture tube has a curved phosphor: the last printed surface (16) is the image surface with
  the radius -350.
- Wavelength: the table does not say it; the indices are those of examples 1 and 3 at 543 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
