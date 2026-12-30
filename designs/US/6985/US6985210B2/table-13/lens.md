# Lithography lens with six mirrors for extreme ultraviolet light, NA 0.28

- lens: US6985210B2/table-13
- source: US6985210B2
- example: Table 13, FIG. 10, in text.md
- type: lithography, mirrors
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.28
- wavelength_um: 0.013
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss. Six aspheric mirrors on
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

- Object at a distance of 380.3445 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.07.
- Field: image heights up to 27.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -1249.5626530714 | -229.082 | mirror | concave mirror |
| 2 | even asphere | 2499.8750062497 | 366.6528 | mirror | concave mirror |
| 3 | even asphere | 877.4700782703 | -437.9153 | mirror | convex mirror |
| 4 | even asphere | 776.6809317064 | 924.0974 | mirror | concave mirror |
| 5 | even asphere | 268.0914835378 | -353.084 | mirror | convex mirror |
| 6 | even asphere | 415.9958733209 | 397.084 | mirror | concave mirror |
| 7 | sphere | infinity |  |  | image |

There is no glass.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.35378E-09 | 5.36841E-14 | -7.86902E-19 | -5.07886E-24 | 0 |
| 2 | 0 | 1.68187E-08 | 2.0557E-12 | 2.4271E-16 | 5.69764E-20 | 0 |
| 3 | -2.760663 | 0 | -3.55779E-15 | 1.03881E-19 | -3.64996E-24 | 0 |
| 4 | 0.019273 | 0 | 5.82746E-18 | -1.77496E-22 | 1.64954E-27 | -6.20361E-33 |
| 5 | 11.6888968 | 0 | -5.53902E-12 | -4.32712E-16 | -1.54425E-19 | 0 |
| 6 | -0.002567 | 0 | -6.78955E-16 | -8.39621E-21 | -2.95854E-25 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.28 |  | 0.0028 | printed | text |
| image | paraxial image behind the last surface of the table |  | 397.084 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the aperture stop is on the second mirror.
- The table gives the distances between the mirrors in parts, with the apertures on the way. They
  are added up here.
- Vertex curvatures are printed. The radii here are 1/CURV.
- Aperture: the numerical aperture 0.28 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives a ring 2 mm wide with the mean radius 26 mm in the image.
- Check of the table: with the full aperture the light on the axis has path differences of about 1.3
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
