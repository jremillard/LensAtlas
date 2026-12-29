# Projection lens for a television tube, wide angle, F/1

- lens: US5029993A/table-8
- source: US5029993A
- example: Table 8, in text.md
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
- Image: surface 10, sphere with the radius -155.52.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.375 | 7.049 | 1.4936 | asphere |
| 2 | 136.144 | 18.453 | air | asphere |
| 3 | 79.961 | 17.3 | 1.59096 |  |
| 4 | -104.859 | 24.496 | air |  |
| 5 | 246.48 | 8.012 | 1.4936 | asphere |
| 6 | -182.659 | 22.6 | air | asphere |
| 7 | -40.024 | 3 | 1.62325 |  |
| 8 | -100 | 2 | 1.41 | cooling liquid |
| 9 | infinity | 13.8 | 1.5401 | glass of the picture tube |
| 10 | -155.52 |  |  | image |

Materials are the index alone, the patent gives no Abbe numbers. The cooling liquid has the index
1.41.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.6508 | -1.6176E-06 | -3.367E-09 | 2.5887E-12 | -5.5889E-16 |
| 2 | 2.2709 | -1.6139E-06 | -2.5776E-09 | 2.6319E-12 | -5.852E-16 |
| 5 | -156.527 | 1.3274E-06 | 2.1805E-10 | -2.2953E-13 | 3.2074E-17 |
| 6 | -34.167 | -7.2389E-08 | 1.5732E-09 | -9.1082E-13 | 1.2742E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the last surface to the place where the edge rays cross the axis | object on the axis, rays at 70 % of the numerical aperture 0.045 at the object | 13.8 | mm | 0.3 | printed | last thickness of the table |
| magnification | magnification, absolute value |  | 0.1 |  | 0.013 | printed | text: 4.5 inch on the tube, 45 inch on the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The phosphor (the image) is an asphere with the radius -155.52, K = -3.0554 and the terms A4 =
  5.8835e-07, A6 = 5.625e-11, A8 = -4.481e-14, A10 = 6.5061e-18. The table above has only its
  radius.
- The spherical aberration of these fast lenses is large, so the paraxial image is up to 1 mm away
  from the phosphor, and the rays of the middle of the aperture meet on it.
- The aspheres have the usual conic constant (CC in the patent) and AD, AE, AF, AG for r to the
  power 4, 6, 8 and 10. The equation itself is a picture.
- Aperture: F-number 1.0 at the tube is printed for these lenses. With the magnification of 0.1 it
  gives the numerical aperture at the screen of about 0.045.
- Field: 600 mm is the printed clear radius of the screen. It fits the printed picture angle (half
  field) of 40 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
