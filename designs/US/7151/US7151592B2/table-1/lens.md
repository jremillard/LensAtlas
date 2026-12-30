# Lithography lens with six mirrors for extreme ultraviolet light, NA 0.22

- lens: US7151592B2/table-1
- source: US7151592B2
- example: Tables 1 and 2, FIG. 1, in text.md
- type: lithography, mirrors
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.22
- wavelength_um: 0.0134
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss. Six aspheric mirrors on
one axis and no lens, because no glass lets light of 13.4 nm pass. Only a narrow ring outside the
axis is used. The light makes an image on the way, behind the second mirror. The angles of the light
on the mirrors are kept small, so that their coatings disturb the picture less.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- All surfaces are mirrors, so the lens needs no index.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 723.7539 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.055.
- Field: image heights up to 31.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -643.5439 | -192.7897 | mirror | concave mirror |
| 2 | sphere | infinity | -99.434 | air | diaphragm |
| 3 | even asphere | -2742.4833 | 706.8599 | mirror | convex mirror |
| 4 | even asphere | -2850.868 | -644.4521 | mirror | concave mirror |
| 5 | even asphere | 1471.844 | 971.062 | mirror | concave mirror |
| 6 | even asphere | 252.1454 | -475.4847 | mirror | convex mirror |
| 7 | even asphere | 558.1165 | 510.4847 | mirror | concave mirror |
| 8 | sphere | infinity |  |  | image |

There is no glass.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.0232 | 2.3506E-09 | -5.2889E-14 | 1.1199E-18 | -2.2037E-23 | 4.1964E-28 |
| 3 | -207.7484 | 1.028E-09 | 2.5446E-14 | 6.3412E-18 | -2.2982E-21 | 3.2649E-25 |
| 4 | -3.9282 | 1.0123E-10 | 8.1343E-17 | -1.5369E-20 | 3.5192E-25 | -3.4955E-30 |
| 5 | 0.1886 | 1.9835E-11 | -1.8278E-16 | 2.1374E-21 | -1.4503E-26 | 5.3855E-32 |
| 6 | 0.9822 | -1.3413E-08 | 9.1993E-13 | -2.2661E-17 | -5.9605E-22 | 2.6224E-25 |
| 7 | 0.0814 | -2.4749E-11 | -5.9262E-17 | -1.287E-23 | -1.407E-26 | 6.3467E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.22 |  | 0.0022 | printed | text |
| image | paraxial image behind the last surface of the table |  | 510.4847 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table names it.
- The distance from mirror 2 to mirror 3 is printed in two parts, with the image between them. They
  are added up here.
- Aperture: the numerical aperture 0.22 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives a ring with a mean radius of 30 mm and a width of 2 mm in the image.
- In the ring of the image that is used, the light only meets within 20 to 40 micrometers (rms radius)
  with this table, and the text promises a nearly perfect picture. So at least two constants of the
  aspheric table are misprinted. Surface 5 (mirror 4) is the most likely place: with A10 = -1.65E-26 for
  -1.4503E-26 the blur is four times less. The right numbers were not found, and the table stays as
  printed.
- Check of the table: with the full aperture the light on the axis has path differences of about 1.7
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
