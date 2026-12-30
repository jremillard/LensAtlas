# Lens that watches the eye through a finder eyepiece, example 2

- lens: US6097892A/example-2
- source: US6097892A
- example: Numerical Example 2 in text.md
- type: eye tracker lens
- elements: 2
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.0697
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
| 1 | 27.6334 | 3.5 | 1.48484 | asphere |
| 2 | -13.336 | 8.8 | air |  |
| 3 | 0.84775 | 1 | 1.48484 | asphere |
| 4 | -1.26282 | 0.772036 | air | asphere |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.10253 | -8.4689E-05 | -2.01808E-07 | 0 |
| 3 | -2.99198 | 0 | 0 | 0 |
| 4 | 3.02129 | -3.68903E+00 | 2.28027E+01 | -3.60645E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_eyepiece | focal length of the eyepiece, surfaces 1 and 2 |  | 19.085 | mm | 0.05 | printed | printed ratio D/f1 with its decimal point corrected, Numerical Example 2 |
| ratio | focal length of surfaces 1 and 2 divided by that of surfaces 3 and 4 |  | 15.416 |  | 0.02 | printed | printed f1/f2, Numerical Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed ratio D/f1 is 9.461 and must be 0.461: the space of 8.8 mm divided by the focal length
  of 19.085 mm.
- The magnification is calculated for the pupil of the eye at the printed distance of 15 mm. The
  patent does not print it.
- The table was read by an AI from the text of the patent and traced before it was taken.
