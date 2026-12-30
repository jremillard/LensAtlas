# Extreme ultraviolet lens with 6 pierced mirrors, 100 times smaller, NA 0.9

- lens: US6894834B2/embodiment-3
- source: US6894834B2
- example: Third table, in text.md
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

- Object at a distance of 1954.1364 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.009.
- Field: not given in the text.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 68.809107 | -450.8028 | mirror | convex mirror with a hole |
| 2 | even asphere | 466.20916 | 538.6037 | mirror | concave mirror with a hole |
| 3 | even asphere | -1048.8997 | -68.8878 | mirror | concave mirror with a hole |
| 4 | even asphere | 123.66657 | 375.9476 | mirror | concave mirror with a hole |
| 5 | even asphere | -661.83527 | -269.5548 | mirror | concave mirror with a hole |
| 6 | even asphere | 540.40033 | 309.5553 | mirror | concave mirror with a hole |
| 7 | sphere | infinity |  |  | image |

There is no glass.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 3.993966 | -1.25979E-07 | -2.40984E-10 | -2.22973E-13 | -1.92806E-16 | 0 | 0 |
| 2 | -0.072178 | 9.97447E-11 | 5.58371E-16 | 2.94983E-21 | 2.11781E-27 | 1.14313E-31 | 1.09251E-37 |
| 3 | 177.846664 | -4.2702E-08 | 3.95468E-12 | 3.32517E-20 | -6.96347E-20 | 1.24958E-24 | 9.52941E-28 |
| 4 | 0.27992 | 5.46076E-09 | 3.59983E-13 | 5.29416E-18 | -6.95655E-23 | 1.93949E-25 | 2.44723E-30 |
| 5 | -0.69606 | 0 | -3.6621E-16 | -3.54668E-22 | -1.33788E-27 | -2.47308E-33 | -1.25578E-38 |
| 6 | -1.256318 | -1.93114E-11 | -1.38066E-15 | 2.59583E-21 | -5.18058E-27 | 7.4852E-33 | 6.5471E-39 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.01 |  | 4e-05 | printed | text |
| na_image | numerical aperture at the image | axis | 0.9 |  | 0.009 | printed | text |
| image | paraxial image behind the last surface of the table |  | 309.5553 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints curvatures. The radii here are 1/curvature.
- The mirrors have holes in the middle, so the center of the beam is lost.
- A path difference of 2.3 wavelengths is 29 nm. The curvatures and terms of the table have six to
  eight digits.
- Aperture: the numerical aperture 0.9 at the image is printed. The one at the object is this times
  the magnification.
- Check of the table: with the full aperture the light on the axis has path differences of about 2.2
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
