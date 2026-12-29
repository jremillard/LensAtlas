# Eyepiece, 4 elements, 14 mm

- lens: US6529335B2/example-1
- source: US6529335B2
- example: Example 1 in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Nikon Corporation from the patent "Eyepiece lens system, telescope, binocular, and
microscope". It has 4 elements and one aspheric surface. The focal length is 14 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -120 | 0.1 | 1.552 / 38.5 | element 1, asphere |
| 2 | -60 | 1.5 | 1.805 / 25.4 | element 2 |
| 3 | 14.9 | 8.5 | 1.589 / 61.1 | element 3 |
| 4 | -14.9 | 0.2 | air |  |
| 5 | 16.5 | 5.2 | 1.589 / 61.1 | element 4 |
| 6 | -56.7 | 13.0041 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A10 |
|---|---|---|---|---|
| 1 | -1 | -1.67E-04 | 1.63E-06 | -3.82E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14 | mm | 0.056 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06529335-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled with a half angle of 27 degrees. It is the apparent
  field at the observer's eye. The lens is traced towards the eye with parallel light, so this value
  is not used.
- Aperture: the plots of the patent are labelled with F-number 3.9. It is the pupil at the
  observer's eye, so it is not used either.
