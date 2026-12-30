# Lithography lens with six mirrors for extreme ultraviolet light, NA 0.3

- lens: US6985210B2/table-14
- source: US6985210B2
- example: Table 14, FIG. 11, in text.md
- type: lithography, mirrors
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.3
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

- Object at a distance of 322.585 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.075.
- Field: image heights up to 27.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -1622.9814168628 | -219.3042 | mirror | concave mirror |
| 2 | even asphere | 1494.5225747635 | 350.5093 | mirror | concave mirror |
| 3 | even asphere | 714.1275860345 | -378.7901 | mirror | convex mirror |
| 4 | even asphere | 695.7441331376 | 861.6988 | mirror | concave mirror |
| 5 | even asphere | 263.8550274937 | -348.5086 | mirror | convex mirror |
| 6 | even asphere | 405.3834927842 | 384.6281 | mirror | concave mirror |
| 7 | sphere | infinity |  |  | image |

There is no glass.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.19402E-09 | 1.09614E-13 | -3.44621E-18 | 1.58573E-22 | -7.07209E-27 | 0 |
| 2 | 0 | 1.69112E-08 | 2.39908E-12 | 2.89763E-16 | 1.00572E-19 | 1.84514E-29 | 0 |
| 3 | 0 | -8.71271E-10 | -1.47622E-15 | -3.40869E-20 | 4.32196E-24 | -2.23484E-28 | 0 |
| 4 | 0 | 2.18165E-12 | 2.65405E-17 | -2.01757E-22 | 1.14856E-28 | 1.49857E-32 | -8.61043E-38 |
| 5 | 0 | 8.54406E-08 | 2.25929E-12 | 3.36372E-16 | 1.92565E-20 | 5.75469E-24 | 0 |
| 6 | 0 | -3.61754E-12 | -8.29704E-16 | -1.5344E-20 | -2.24433E-25 | -5.91279E-30 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.3 |  | 0.003 | printed | text |
| image | paraxial image behind the last surface of the table |  | 384.6281 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the aperture stop is on the second mirror.
- The table gives the distances between the mirrors in parts, with the apertures on the way. They
  are added up here.
- Vertex curvatures are printed. The radii here are 1/CURV.
- The term A of mirror 4 is printed as 2.18165E+12. It is read as E-12.
- Misprint: the term E (A12) of mirror 6 is printed as 5.91279E-30. -5.91279e-30 is used. In the
  ring that is used the blur in the image is then 0.6 micrometer instead of 10, and on the axis 1.4
  wavelengths are left instead of 5.8.
- Aperture: the numerical aperture 0.3 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives a ring 2 mm wide with the mean radius 26 mm in the image.
- Check of the table: with the full aperture the light on the axis has path differences of about 1.4
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
