# Projection lens for a television tube, wide angle, F/1

- lens: US5029993A/table-1
- source: US5029993A
- example: Table 1, in text.md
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
- Image: surface 10, sphere with the radius -119.63.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.9391 | 7.0487 | 1.4936 | asphere |
| 2 | 123.69 | 16.5904 | air | asphere |
| 3 | 86.3 | 17.3 | 1.62286 |  |
| 4 | -101.822 | 29.6586 | air |  |
| 5 | 181.3277 | 8.012 | 1.4936 | asphere |
| 6 | -152.796 | 17.6 | air | asphere |
| 7 | -40.234 | 3 | 1.5401 |  |
| 8 | infinity | 4.2 | 1.41 | cooling liquid |
| 9 | infinity | 13.8 | 1.5401 | glass of the picture tube |
| 10 | -119.63 |  |  | image |

Materials are the index alone, the patent gives no Abbe numbers. The cooling liquid has the index
1.41.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -6.3741 | -1.769E-06 | -3.445E-09 | 2.5723E-12 | -5.3853E-16 |
| 2 | 0.2738 | -1.8085E-06 | -2.5767E-09 | 2.6339E-12 | -5.7156E-16 |
| 5 | -138.085 | 1.8057E-06 | -7.4569E-10 | -5.7472E-13 | 7.5759E-17 |
| 6 | -1.8908 | 4.8071E-08 | 1.2516E-09 | -1.459E-12 | 1.5522E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the last surface to the place where the edge rays cross the axis | object on the axis, rays at 70 % of the numerical aperture 0.045 at the object | 13.8 | mm | 0.3 | printed | last thickness of the table |
| magnification | magnification, absolute value |  | 0.1 |  | 0.013 | printed | text: 4.5 inch on the tube, 45 inch on the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The phosphor (the image) is an asphere with the radius -119.63, K = -3.0554 and the terms A4 =
  8.4036e-07, A6 = 8.036e-11, A8 = -6.4008e-14, A10 = 6.4367e-16. The table above has only its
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
