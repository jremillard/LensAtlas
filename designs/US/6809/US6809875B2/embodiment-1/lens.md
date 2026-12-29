# Eyepiece, 3 elements, 13.33 mm

- lens: US6809875B2/embodiment-1
- source: US6809875B2
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.33
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Olympus Corporation from the patent "Eyepiece optical system". It has 3 elements and
3 aspheric surfaces. The focal length is 13.33 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.5423 | 2.1536 | 1.58874 / 30.49 | element 1, asphere |
| 2 | -13.4846 | 0.5259 | air |  |
| 3 | 38.485 | 3.4437 | 1.49445 / 57.66 | element 2 |
| 4 | -7.545 | 1.5645 | air |  |
| 5 | 203.3223 | 18.5223 | 1.49445 / 57.66 | element 3, asphere |
| 6 | -13.2403 | 2.1664 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.3146E-03 | 0 | 0 | 0 |
| 5 | 0 | 1.3675E-04 | -8.6996E-06 | 0 | 0 |
| 6 | 0 | 2.7486E-05 | 1.9162E-06 | -1.1915E-07 | 1.9133E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.33 | mm | 0.0533 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06809875-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Stop: the pupil is at the observer's eye, 16.5 behind surface 6 as printed in the patent. The
  lens is traced towards the eye with parallel light, so this place is not used.
- Field: the plots of the patent are labelled with an image height of 2.52 in front of the eyepiece.
  The lens is traced towards the eye with parallel light, so this value is not used.
- Aperture: the plots of the patent are labelled with a numerical aperture of 0.148 for the same
  image, so it is not used either.
