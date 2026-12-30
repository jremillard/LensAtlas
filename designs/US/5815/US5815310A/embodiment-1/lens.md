# Six-mirror lithography system for 13 nm (extreme ultraviolet), 4 times smaller, NA 0.25

- lens: US5815310A/embodiment-1
- source: US5815310A
- example: Tables 1 and 1A, FIG. 1, in text.md
- type: lithography, mirrors
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: mirrors in vacuum
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.25
- object_field_mm: 124
- wavelength_um: 0.013
- reading: AI

## Description

A mirror system for step-and-scan machines that print computer chips with extreme ultraviolet light,
by David M. Williamson at SVG Lithography Systems. Six aspheric mirrors around one axis image a
ring-shaped part of the mask onto the wafer. The third and fourth mirror work as a field mirror:
they turn light that runs away from the axis back to it. An image of the mask lies between the
mirrors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The mirrors need no index.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 763.115 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.0625.
- Field: object heights up to 124.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -489.7687312 | -192.0526 | mirror | mirror M1, concave |
| 2 | even asphere | -403.0860266 | 432.1152 | mirror | mirror M2, stop |
| 3 | even asphere | -2071.251036 | -490.5496 | mirror | mirror M3, concave |
| 4 | even asphere | 985.6392363 | 748.3568 | mirror | mirror M4, concave |
| 5 | even asphere | 281.5814742 | -320.699 | mirror | mirror M5, convex |
| 6 | even asphere | 386.3614411 | 343.0082 | mirror | mirror M6, concave |
| 7 | sphere | infinity |  |  | image |

A mirror sends the light back into the material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.26871E-10 | -1.09535E-15 | 1.29067E-20 | 8.6898E-26 |
| 2 | 0 | 1.0597E-08 | 4.81436E-13 | -1.1075E-15 | 7.52743E-19 |
| 3 | 0 | 2.18257E-11 | 2.87915E-15 | -6.04832E-20 | 3.68423E-25 |
| 4 | 0 | 3.42885E-11 | -4.85608E-16 | -3.57675E-22 | 1.81445E-26 |
| 5 | 0 | 1.77414E-08 | 1.15815E-12 | 7.13212E-17 | -4.35391E-21 |
| 6 | 0 | 1.36198E-10 | 1.22849E-15 | 8.27928E-21 | 1.16903E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Term A8 of mirror M3 is printed as 6.04832E-20. With it the rays from the ring field miss each
  other by 20 micrometers and the image is 0.6 percent too large. With a minus sign the wave error
  is 2 nanometers, the magnification 0.2500, and the light meets the wafer at right angles within
  0.01 degrees. No other change of one digit, sign or power of ten comes near. The minus sign is
  taken as lost in print.
- Traced in three dimensions from the ring field at 30 mm on the wafer, at NA 0.25: wave error 2.2
  nm rms after tilt. The light has a wavelength of 13 nm.
- Only a ring of the field is used: object heights 116 to 124.
- The patent prints curvatures. The radii are 1 divided by them.
- The table has rows without a surface that only print a beam diameter. Their spaces were added to
  the next ones. The light uses a ring around the axis, so mirrors are cut off on one side to let it
  pass.
- The table was read by an AI from the text of the patent and traced before it was taken.
