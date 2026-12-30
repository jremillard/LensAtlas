# Three mirrors for lithography with X-rays, F/39

- lens: US5153898A/example-1-15
- source: US5153898A
- example: Example 1-15, in text.md
- type: lithography, mirrors
- elements: 3
- surfaces: sphere, conic, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 1
- numerical_aperture: 0.012821
- wavelength_um: 0.0133
- reading: AI

## Description

A system of three mirrors for printing with soft X-rays, by Canon. A concave, a convex and a second
concave mirror on one axis copy the mask at its own size. The middle mirror is the stop. Only a ring
outside the axis is used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- All surfaces are mirrors, so the lens needs no index.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 934.6 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.012821.
- Field: image heights up to 90.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | -834.76 | -266.67 | mirror | concave mirror M1 |
| 2 | conic | -306.69 | 107.85 | mirror | convex mirror M2, stop |
| 3 | conic | -483.92 | -895.38 | mirror | concave mirror M3 |
| 4 | sphere | infinity |  |  | image |

There is no glass.

| surface | K |
|---|---|
| 1 | -1.82882 |
| 2 | -1.83789 |
| 3 | -1.19285 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 1 |  | 0.004 | printed | text |
| f_number_image | F-number at the image |  | 39 |  | 0.39 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: calculated from the effective F-number that is printed, as 0.5 / F times the
  magnification.
- Field: the ring runs from 70 to 90 mm. The size of the image field is 36 mm x 18 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The last thickness is calculated from the printed distances: l2 - d1 - d2.
- Wavelength: 13.3 nm is used here for the check, a common line for such mirrors. The patent prints
  "13.3 angstroms", 100 and 200 angstroms with the contrast. A mirror system traces the same at all
  of them. Printed resolution: 0.35 um.
- The table was read by an AI from the text of the patent and traced before it was taken.
