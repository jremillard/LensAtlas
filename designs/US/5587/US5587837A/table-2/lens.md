# Eyepiece, 6 elements, 37.084 mm

- lens: US5587837A/table-2
- source: US5587837A
- example: Table 2 in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 37.084
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: AI

## Description

An eyepiece by Hughes Electronics from the patent "Binocular eyepiece with extended eye relief". It
has 6 elements with spherical surfaces only. The focal length is 37.084 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.56765 | 7.62 | 1.791896 / 25.98 | element 1 |
| 2 | -27.15108 | 0.5595163 | air |  |
| 3 | 236.5474 | 12.7 | 1.723398 / 50.62 | element 2 |
| 4 | -44.69333 | 0.5595163 | air |  |
| 5 | -670.814 | 12.7 | 1.694011 / 54.92 | element 3 |
| 6 | -47.60189 | 3.429 | 1.791896 / 25.98 | element 4 |
| 7 | 58.77458 | 2.238065 | air |  |
| 8 | 86.04072 | 10.16 | 1.723398 / 50.62 | element 5 |
| 9 | -112.6421 | 1.398791 | air |  |
| 10 | 62.72225 | 7.62 | 1.723398 / 50.62 | element 6 |
| 11 | infinity | 28.321 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 37.084 | mm | 0.148 | printed | the lens table of Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US05587837-1.zmx` from the page
  [eyepieces](https://www.lens-designs.com/eyepieces) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.7919 here, 1.78472 or 1.78472 there;
  index of surface 5: 1.69401 here, 1.691 there; index of surface 6: 1.7919 here, 1.78472 or 1.78472
  there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 1.46004). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The eyepiece is listed from the display to the eye. The exit pupil is 2.5 inches behind surface 11
  and the display 0.500547 in front of surface 1.
- Converted from inches.
- Stop: the pupil is at the observer's eye, 2.5 inches (63.5 mm) behind surface 11 as printed in the
  patent. The lens is traced towards the eye with parallel light, so this place is not used.
- Field: the patent gives a half angle of 18.8 degrees. It is the apparent field at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
- Aperture: the patent gives F-number 4.64. It belongs to the pupil at the observer's eye, so it is
  not used either.
- Index: the patent does not say for which light it is. All 3 glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.694011 is the glass with 1.69100 at the
  d line.
