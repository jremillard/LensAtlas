# Lithography lens with six mirrors for extreme ultraviolet light, NA 0.2

- lens: US6985210B2/table-11
- source: US6985210B2
- example: Table 11, FIG. 8, in text.md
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

- Object at a distance of 443.7069 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.04.
- Field: image heights up to 27.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 2834.4671201814 | -358.4667 | mirror | convex mirror |
| 2 | even asphere | 1020.7102101642 | 749.0147 | mirror | concave mirror |
| 3 | even asphere | 848.4426834545 | -494.6729 | mirror | convex mirror |
| 4 | sphere | 804.1041475692 | 890.676 | mirror | concave mirror |
| 5 | even asphere | 295.1315106011 | -281.6969 | mirror | convex mirror |
| 6 | even asphere | 358.8602598148 | 341.701 | mirror | concave mirror |
| 7 | sphere | infinity |  |  | image |

There is no glass.

| surface | K | A6 | A8 |
|---|---|---|---|
| 1 | -58.23884 | 2.14093E-15 | 2.29498E-20 |
| 2 | -4.160335 | 1.54696E-15 | 8.15622E-21 |
| 3 | -2.136423 | -1.78563E-16 | 3.45455E-20 |
| 4 | 0 | 0 | 0 |
| 5 | 2.909987 | 7.90123E-13 | 7.04899E-17 |
| 6 | 0.062534 | 2.79526E-16 | 7.00741E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.2 |  | 0.002 | printed | text |
| image | paraxial image behind the last surface of the table |  | 341.701 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: the image is not as sharp as it must be: in the ring that is used the blur is 3 to 18
  micrometers. A number must have a misprint; it could not be found from the text.
- Stop: the aperture stop is on the second mirror.
- The table gives the distances between the mirrors in parts, with the apertures on the way. They
  are added up here.
- Vertex curvatures are printed. The radii here are 1/CURV.
- Aperture: the numerical aperture 0.2 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives a ring 2 mm wide with the mean radius 26 mm in the image.
- Check of the table: with the full aperture the light on the axis has path differences of about 1.4
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
