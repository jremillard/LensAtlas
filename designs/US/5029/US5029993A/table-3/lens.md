# Projection lens for a television tube, wide angle, F/1

- lens: US5029993A/table-3
- source: US5029993A
- example: Table 3, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for projection television sets, by Hitachi. It throws the picture of a small one-color tube
on a screen only 70 cm away, ten times larger. One glass lens does most of the work, two thin
aspheric plastic lenses correct it, and a concave lens touches the cooling liquid of the tube. The
phosphor of the tube is curved. In the table the light goes from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent does not say for which wavelength the refractive indices are.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 701 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.045.
- Field: object heights up to 600.
- Image: surface 10, sphere with the radius -261.57.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.043 | 9 | 1.4936 | asphere |
| 2 | 120.731 | 21.896 | air | asphere |
| 3 | 73.7529 | 17.3 | 1.62286 |  |
| 4 | -111.438 | 22.758 | air |  |
| 5 | -6456.544 | 4.012 | 1.4936 | asphere |
| 6 | -149.016 | 19 | air | asphere |
| 7 | -38.0291 | 3 | 1.5401 |  |
| 8 | infinity | 4 | 1.41 | cooling liquid |
| 9 | infinity | 11.28 | 1.5401 | glass of the picture tube |
| 10 | -261.57 |  |  | image |

Materials are the index alone, the patent gives no Abbe numbers. The cooling liquid has the index
1.41.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.9269 | -5.3664E-07 | -1.3606E-09 | -4.1492E-13 | 4.0028E-16 |
| 2 | -3.5202 | -5.7934E-07 | -9.7981E-10 | -3.152E-14 | 3.5722E-16 |
| 5 | -9548.79 | 7.0702E-07 | -1.4524E-09 | 2.665E-12 | -1.5654E-15 |
| 6 | -11.365 | 7.5329E-07 | 2.5017E-09 | -1.2457E-12 | 3.0134E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the last surface to the place where the edge rays cross the axis | object on the axis, rays at 70 % of the numerical aperture 0.045 at the object | 11.28 | mm | 0.3 | printed | last thickness of the table |
| magnification | magnification, absolute value |  | 0.1 |  | 0.013 | printed | text: 4.5 inch on the tube, 45 inch on the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The phosphor (the image) is an asphere with the radius -261.57, K = -54.824 and the terms A4 =
  5.513e-08, A6 = 3.1435e-11, A8 = 1.6143e-14, A10 = -8.0448e-18. The table above has only its
  radius.
- The spherical aberration of these fast lenses is large, so the paraxial image is up to 1 mm away
  from the phosphor, and the rays of the middle of the aperture meet on it.
- The aspheres have the usual conic constant (CC in the patent) and AD, AE, AF, AG for r to the
  power 4, 6, 8 and 10. The equation itself is a picture.
- Aperture: F-number 1.0 at the tube is printed for these lenses. With the magnification of 0.1 it
  gives the numerical aperture at the screen of about 0.045.
- Field: 600 mm is the printed clear radius of the screen. Seen from the lens that is a half angle of
  about 40 degrees; the text speaks of 45 degrees for the invention.
- The table was read by an AI from the text of the patent and traced before it was taken.
