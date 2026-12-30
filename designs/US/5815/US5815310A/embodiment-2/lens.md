# Six-mirror lithography system for 193 nm, 4 times smaller, NA 0.55

- lens: US5815310A/embodiment-2
- source: US5815310A
- example: Tables 2 and 2A, FIG. 2, in text.md
- type: lithography, mirrors
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: mirrors in vacuum
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.55
- object_field_mm: 122.0
- wavelength_um: 0.193
- reading: AI

## Description

A mirror system for step-and-scan machines that print computer chips with light of 193 nm, by David
M. Williamson at SVG Lithography Systems. Six aspheric mirrors around one axis image a ring-shaped
part of the mask onto the wafer. The light leaves the mask and meets the wafer at right angles.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The mirrors need no index.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 672.354 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.1375.
- Field: object heights up to 122.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -543.0916033 | -264.5379 | mirror | mirror M1, concave |
| 2 | even asphere | -290.050962 | 390.2371 | mirror | mirror M2, convex, stop |
| 3 | even asphere | -1351.424401 | -260 | mirror | mirror M3, concave |
| 4 | even asphere | 687.3655341 | 440.5871 | mirror | mirror M4, concave |
| 5 | even asphere | 224.9921253 | -186.2863 | mirror | mirror M5, convex |
| 6 | even asphere | 226.1041798 | 206.2863 | mirror | mirror M6, concave |
| 7 | sphere | infinity |  |  | image |

A mirror sends the light back into the material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.24506E-12 | -1.06529E-15 | 1.40153E-20 | -1.45525E-26 | 0 |
| 2 | 0 | 2.70239E-08 | 6.29102E-12 | 1.39941E-15 | -1.11823E-19 | 3.43046E-23 |
| 3 | 0 | 3.47651E-10 | 1.86467E-16 | -3.27086E-20 | 1.15234E-25 | 0 |
| 4 | 0 | -6.10242E-11 | 7.82453E-16 | -8.98158E-21 | -4.15911E-26 | 0 |
| 5 | 0 | 1.67615E-07 | 1.75232E-11 | 8.40253E-16 | 8.38291E-20 | 6.03283E-23 |
| 6 | 0 | 5.24492E-10 | 8.43072E-15 | 4.12933E-19 | -9.7652E-24 | 5.1581E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced in three dimensions from the ring field at 30 mm on the wafer, at NA 0.55: magnification
  0.25000, wave error 10 nm rms, 23 nm rms at the edges of the ring. The light meets mask and wafer
  at right angles within 0.03 degrees, as the patent says.
- Only a ring of the field is used: object heights 118 to 122.
- The patent prints curvatures. The radii are 1 divided by them.
- The table has rows without a surface that only print a beam diameter. Their spaces were added to
  the next ones. The light uses a ring around the axis, so mirrors are cut off on one side to let it
  pass.
- The table was read by an AI from the text of the patent and traced before it was taken.
