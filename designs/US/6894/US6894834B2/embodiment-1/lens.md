# Extreme ultraviolet lens with 4 pierced mirrors, 100 times smaller, NA 0.7

- lens: US6894834B2/embodiment-1
- source: US6894834B2
- example: First table, in text.md
- type: lithography, mirrors
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.01
- numerical_aperture: 0.7
- wavelength_um: 0.013
- reading: AI

## Description

A lens by Carl Zeiss that makes a picture 100 times smaller with light of 13 nm. It has 4 mirrors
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

- Object at a distance of 1684.0346 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.007.
- Field: not given in the text.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 61.269179 | -68.8152 | mirror | convex mirror with a hole |
| 2 | even asphere | 80.043608 | 344.7808 | mirror | concave mirror with a hole |
| 3 | even asphere | -612.63999 | -204.7447 | mirror | concave mirror with a hole |
| 4 | even asphere | 454.30798 | 244.7445 | mirror | concave mirror with a hole |
| 5 | sphere | infinity |  |  | image |

There is no glass.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.721125 | -1.13241E-06 | -7.44173E-10 | -1.20959E-13 | 1.82841E-16 | 5.01736E-33 | 2.59205E-34 |
| 2 | 0.37472 | -1.34649E-07 | -2.20696E-11 | -3.8707E-15 | -5.51394E-19 | -7.6182E-23 | -4.74274E-26 |
| 3 | -8.138119 | 3.08966E-10 | 8.8305E-14 | 1.52159E-20 | 1.03323E-23 | -8.43173E-29 | 2.01064E-33 |
| 4 | 1.243485 | 4.66665E-10 | -4.05558E-15 | 4.03013E-20 | -5.9469E-25 | 6.74937E-30 | -3.83976E-35 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.01 |  | 4e-05 | printed | text |
| na_image | numerical aperture at the image | axis | 0.7 |  | 0.007 | printed | text |
| image | paraxial image behind the last surface of the table |  | 244.7445 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the minus sign of the term D (A12) of the mirrors 2 and 3 stands at the wrong place in
  the text. With it the path difference falls from thousands of wavelengths to about one.
- The table prints curvatures. The radii here are 1/curvature.
- The mirrors have holes in the middle, so the center of the beam is lost.
- A path difference of 1.2 wavelengths is 15 nm. The curvatures and terms of the table have six to
  eight digits.
- Aperture: the numerical aperture 0.7 at the image is printed. The one at the object is this times
  the magnification.
- Check of the table: with the full aperture the light on the axis has path differences of about 1.2
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
