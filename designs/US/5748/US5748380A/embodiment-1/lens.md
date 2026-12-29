# Eyepiece, 7 elements, 10.5 mm

- lens: US5748380A/embodiment-1
- source: US5748380A
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by Nikon Corporation from the patent "Eyepiece lens with long eye relief". It has 7
elements with spherical surfaces only. The focal length is 10.5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -81.4 | 1.5 | 1.58913 / 61.09 | element 1 |
| 2 | 15.71 | 3 | 1.80458 / 25.5 | element 2 |
| 3 | 22.99 | 34.1 | air |  |
| 4 | -180 | 5 | 1.62041 / 60.14 | element 3 |
| 5 | -29.5 | 0.2 | air |  |
| 6 | -52.88 | 1.5 | 1.80458 / 25.5 | element 4 |
| 7 | 28.92 | 10 | 1.58913 / 61.09 | element 5 |
| 8 | -30.26 | 0.2 | air |  |
| 9 | 44 | 5 | 1.62041 / 60.14 | element 6 |
| 10 | -106.43 | 0.2 | air |  |
| 11 | 22.06 | 4.5 | 1.58913 / 61.09 | element 7 |
| 12 | 70 | 19.7352 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.5 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US05748380-1.zmx` from the page
  [eyepieces](https://www.lens-designs.com/eyepieces) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 5: 0.2 here, 0.26 there; thickness of
  surface 8: 0.2 here, 0.29 there.
- Field: the plots of the patent are labelled up to a half angle of 34 degrees. It is the apparent
  field at the observer's eye. The lens is traced towards the eye with parallel light, so this value
  is not used.
- Aperture: the plots of the patent are labelled up to F-number 3.5. It is the pupil at the
  observer's eye, so it is not used either.
