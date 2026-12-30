# Lens that watches the eye through a finder eyepiece, example 1

- lens: US6097892A/example-1
- source: US6097892A
- example: Numerical Example 1 in text.md
- type: eye tracker lens
- elements: 2
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.0716
- wavelength_um: 0.5876
- reading: AI

## Description

The part of a camera finder by Canon that finds out where the photographer looks. Infrared light
from the eye goes through the eyepiece, surfaces 1 and 2, and a tiny lens behind it, surfaces 3 and
4, that makes a small picture of the eye on a sensor. The eyepiece also shows the finder screen;
that light path is not listed in the patent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent does not say to which wavelength the index belongs.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15 from surface 1, the pupil of the eye.
- Stop: not given in the text. Use surface 3. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.209 | 3.5 | 1.48484 |  |
| 2 | -15.28097 | 8.8 | air | asphere |
| 3 | 0.89129 | 1 | 1.48484 | asphere |
| 4 | -1.11759 | 0.7807851 | air | asphere |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -4.4 | 0 | 5E-08 | 0 |
| 3 | -2.83057 | 0 | 0 | 0 |
| 4 | 0.2262 | -1.96622E+00 | 8.9678E+00 | -1.02278E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_eyepiece | focal length of the eyepiece, surfaces 1 and 2 |  | 17.742 | mm | 0.05 | printed | printed ratio D/f1, Numerical Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed ratio f1/f2 of 17.742 belongs to example 3; the table gives 14.53. The other printed
  ratios, r1/r2 = -0.798 among them, agree with the table.
- The magnification is calculated for the pupil of the eye at the printed distance of 15 mm. The
  patent does not print it.
- The table was read by an AI from the text of the patent and traced before it was taken.
