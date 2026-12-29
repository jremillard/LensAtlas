# Projection television lens with liquid cooling, 110.52 mm F/1.1, example 4

- lens: US5048940A/example-4
- source: US5048940A
- example: Example 4, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 110.52
- f_number: 1.1
- half_field_deg: 26.5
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

- Object at a distance of 1063.776 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.5 degrees.
- Image: surface 18, sphere with the radius -350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.775 | 25 | 1.59162/61.2 |  |
| 2 | -1064.7 | 1 | air |  |
| 3 | 123.11 | 5 | 1.49425/57.0 | asphere |
| 4 | 98.091 | 13 | air | asphere |
| 5 | -304.14 | 5 | 1.70490/30.1 |  |
| 6 | 156.1 | 18.02 | air |  |
| 7 | 69.091 | 26 | 1.59162/61.2 |  |
| 8 | -108.76 | 5 | 1.62444/36.3 |  |
| 9 | -185.36 | 1 | air |  |
| 10 | infinity | 11.036 | air | stop |
| 11 | 162.12 | 8.8 | 1.49425/57.0 | asphere |
| 12 | -863.74 | 11.425 | air | asphere |
| 13 | -67.517 | 8 | 1.49425/57.0 | asphere |
| 14 | -54.659 | 8 | air |  |
| 15 | -48.276 | 5.5 | 1.62444/36.3 |  |
| 16 | -334.62 | 26 | 1.41651 | cooling liquid |
| 17 | infinity | 14.15 | 1.53980 | face plate of the tube |
| 18 | -350 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.4064E-06 | 8.4568E-10 | -4.3914E-13 | 8.2383E-17 |
| 4 | 0 | -1.3621E-06 | 1.2674E-09 | -6.8305E-13 | 1.4776E-16 |
| 11 | 0 | -1.911E-06 | 7.4199E-10 | -1.5371E-12 | 6.342E-17 |
| 12 | 0 | -1.4887E-06 | 8.1016E-12 | -7.9555E-13 | 8.8071E-18 |
| 13 | 0 | -6.5405E-07 | -5.5931E-10 | 6.9976E-13 | -2.6187E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 110.52 | mm | 0.442 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length follows from the table as 110.88; the patent prints 110.52.
- The object is the screen. Its distance is calculated from the printed magnification 8.44; the
  picture then lies 14.68 behind the last surface, the patent prints 14.15 (this lens is so fast and
  the liquid so thick that the best focus is not the paraxial one).
- The picture tube has a curved phosphor: the last printed surface (18) is the image surface with
  the radius -350.
- Wavelength: the table does not say it; the indices are those of examples 1 and 3 at 543 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
