# Extreme ultraviolet lens with 6 pierced mirrors, 100 times smaller, NA 0.9

- lens: US6894834B2/embodiment-2
- source: US6894834B2
- example: Second table, in text.md
- type: lithography, mirrors
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: -0.01
- numerical_aperture: 0.9
- wavelength_um: 0.013
- reading: AI

## Description

A lens by Carl Zeiss that makes a picture 100 times smaller with light of 13 nm. It has 6 mirrors
with holes in the middle and no lens. Turned around it is a microscope objective. It was made for
writing on a wafer with a field of tiny tilting mirrors instead of a mask. The light makes an image
on the way.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- All surfaces are mirrors, so the lens needs no index.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1533.8845 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.009.
- Field: not given in the text.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 68.393137 | -447.4711 | mirror | convex mirror with a hole |
| 2 | even asphere | 464.27626 | 558.0315 | mirror | concave mirror with a hole |
| 3 | even asphere | -1311.5786 | -60.5605 | mirror | concave mirror with a hole |
| 4 | even asphere | 117.75012 | 376.0924 | mirror | concave mirror with a hole |
| 5 | even asphere | -681.93752 | -265.5321 | mirror | concave mirror with a hole |
| 6 | even asphere | 538.2392 | 305.5553 | mirror | concave mirror with a hole |
| 7 | sphere | infinity |  |  | image |

There is no glass.

| surface | K | A6 | A8 |
|---|---|---|---|
| 1 | 4.236799 | -2.34672E-10 | 2.25315E-13 |
| 2 | 0.031898 | 1.71983E-16 | 4.27637E-21 |
| 3 | 381.118675 | -2.25582E-12 | -7.14313E-16 |
| 4 | 0.414914 | 1.39628E-13 | -3.22627E-17 |
| 5 | -0.715112 | -2.04954E-16 | -6.04643E-22 |
| 6 | -1.171636 | -1.34911E-15 | 1.97533E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.01 |  | 4e-05 | printed | text |
| na_image | numerical aperture at the image | axis | 0.9 |  | 0.009 | printed | text |
| image | paraxial image behind the last surface of the table |  | 305.5553 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints curvatures. The radii here are 1/curvature.
- The mirrors have holes in the middle, so the center of the beam is lost.
- A path difference of 0.6 wavelengths is 8 nm. The curvatures and terms of the table have six to
  eight digits.
- Aperture: the numerical aperture 0.9 at the image is printed. The one at the object is this times
  the magnification.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.6 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
