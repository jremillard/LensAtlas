# Lithography lens with six mirrors for extreme ultraviolet light, NA 0.2

- lens: US6985210B2/table-10
- source: US6985210B2
- example: Table 10, FIG. 6, in text.md
- type: lithography, mirrors
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.2
- wavelength_um: 0.013
- reading: AI

## Description

A five times reducing lens for wafer steppers and scanners, by Carl Zeiss. Six aspheric mirrors on
one axis and no lens, because no glass lets light of 13 nm pass. Only a narrow ring outside the axis
is used. The light makes an image on the way.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- All surfaces are mirrors, so the lens needs no index.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 493.9384 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.04.
- Field: image heights up to 27.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 3144.6540880503 | -413.0257 | mirror | convex mirror |
| 2 | even asphere | 1053.4299679757 | 747.822 | mirror | concave mirror |
| 3 | even asphere | 788.9421863166 | -498.5484 | mirror | convex mirror |
| 4 | even asphere | 807.4283407348 | 889.9014 | mirror | concave mirror |
| 5 | even asphere | 303.1295090514 | -281.5288 | mirror | convex mirror |
| 6 | even asphere | 360.2785673883 | 341.449 | mirror | concave mirror |
| 7 | sphere | infinity |  |  | image |

There is no glass.

| surface | K | A6 | A8 | A10 |
|---|---|---|---|---|
| 1 | -27.686599 | 1.32694E-15 | 2.00546E-20 | -8.49471E-25 |
| 2 | -3.998204 | 4.03849E-15 | -6.15047E-20 | 2.73303E-25 |
| 3 | 0.424198 | 1.58766E-15 | -8.27965E-20 | 2.80328E-24 |
| 4 | 0.023155 | 2.46048E-17 | -1.08266E-22 | 3.75259E-28 |
| 5 | 2.902916 | 1.55628E-12 | -6.71619E-17 | -5.30379E-21 |
| 6 | 0.072942 | 2.96285E-16 | 3.99125E-21 | 4.55007E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.2 |  | 0.002 | printed | text |
| image | paraxial image behind the last surface of the table |  | 341.449 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the aperture stop is on the second mirror.
- The table gives the distances between the mirrors in parts, with the apertures on the way. They
  are added up here.
- Vertex curvatures are printed. The radii here are 1/CURV.
- Aperture: the numerical aperture 0.2 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives a ring 2 mm wide with the mean radius 26 mm in the image.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.9 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
