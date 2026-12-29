# Three mirrors for lithography with X-rays, F/30

- lens: US5153898A/example-1-9
- source: US5153898A
- example: Example 1-9, in text.md
- type: lithography, mirrors
- elements: 3
- surfaces: sphere, conic, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.016667
- wavelength_um: 0.0133
- reading: AI

## Description

A system of three mirrors for printing chips with soft X-rays, by Canon. A concave, a convex and a
second concave mirror on one axis make a reduced image. The middle mirror is the stop. Only a ring
outside the axis is used, where the light passes beside the mirrors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- All surfaces are mirrors, so the lens needs no index.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2577.4 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.0033334.
- Field: image heights up to 40.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | -1271.98 | -330 | mirror | concave mirror M1 |
| 2 | conic | -427.01 | 330 | mirror | convex mirror M2, stop |
| 3 | conic | -642.81 | -597.9 | mirror | concave mirror M3 |
| 4 | sphere | infinity |  |  | image |

There is no glass.

| surface | K |
|---|---|
| 1 | -2.26097 |
| 2 | -0.12295 |
| 3 | 0.11246 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| f_number_image | F-number at the image |  | 30 |  | 0.3 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: calculated from the effective F-number that is printed, as 0.5 / F times the
  magnification.
- Field: the ring runs from 10 to 40 mm. The size of the image field is 40 mm x 20 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The last thickness is calculated from the printed distances: l2 - d1 - d2.
- Wavelength: 13.3 nm is used here for the check, a common line for such mirrors. The patent prints
  "13.3 angstroms", 100 and 200 angstroms with the contrast. A mirror system traces the same at all
  of them. Printed resolution: 0.25 um.
- Example 1-10 of the patent has the same mirrors with the F-number 15, image heights from 20 to 37
  mm and a resolution of 0.35 um. It is not filed on its own.
- The table was read by an AI from the text of the patent and traced before it was taken.
