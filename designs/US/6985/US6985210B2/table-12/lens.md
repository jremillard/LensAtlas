# Lithography lens with six mirrors for extreme ultraviolet light, NA 0.2

- lens: US6985210B2/table-12
- source: US6985210B2
- example: Table 12, FIG. 9, in text.md
- type: lithography, mirrors
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.2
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

- Object at a distance of 557.6116 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.05.
- Field: image heights up to 27.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 6308.7502365781 | -473.5521 | mirror | convex mirror |
| 2 | even asphere | 1111.9512520571 | 664.0351 | mirror | concave mirror |
| 3 | even asphere | 530.2845506899 | -589.6543 | mirror | convex mirror |
| 4 | even asphere | 924.6673509205 | 1073.4448 | mirror | concave mirror |
| 5 | even asphere | 371.6532623723 | -276.2668 | mirror | convex mirror |
| 6 | even asphere | 355.8262998335 | 335.2668 | mirror | concave mirror |
| 7 | sphere | infinity |  |  | image |

There is no glass.

| surface | K | A6 | A8 | A10 |
|---|---|---|---|---|
| 1 | 441.00807 | -3.49916E-16 | 1.27478E-19 | -3.37021E-25 |
| 2 | -5.032907 | -6.95852E-15 | -7.53236E-20 | -2.74751E-24 |
| 3 | 0.913039 | -1.601E-15 | -9.5385E-20 | 1.30729E-26 |
| 4 | 0.038602 | 2.48925E-18 | -5.29046E-24 | -4.37117E-31 |
| 5 | 7.253316 | -5.70008E-13 | -9.32236E-17 | -6.09046E-21 |
| 6 | 0.150957 | 1.30822E-15 | 1.86627E-20 | 5.08158E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.2 |  | 0.002 | printed | text |
| image | paraxial image behind the last surface of the table |  | 335.2668 | mm | 0.05 | printed | last thickness of the table |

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
  differences of about 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
