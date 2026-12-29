# Eyepiece, 5 elements, 25 mm

- lens: US6104542A/embodiment-1
- source: US6104542A
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Nikon Corporation from the patent "Wide-angle eyepiece lens with large eye relief".
It has 5 elements and one aspheric surface. The focal length is 25 mm.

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
| 1 | 257.17 | 4.2 | 1.79668 / 45.4 | element 1 |
| 2 | -35.73 | 6.1 | air |  |
| 3 | -20.07 | 4.3 | 1.80518 / 25.3 | element 2 |
| 4 | 70.81 | 4.9 | 1.5168 / 64.1 | element 3 |
| 5 | -32.81 | 0.2 | air |  |
| 6 | 80.51 | 4.2 | 1.713 / 53.9 | element 4 |
| 7 | -47.07 | 0.2 | air | asphere |
| 8 | 37.08 | 5.5 | 1.7481 / 52.3 | element 5 |
| 9 | 616.07 | 18.4819 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 7.6325E-07 | -1.6586E-09 | -1.7018E-12 | 3.5023E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06104542-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent run up to a half angle of 27.5 degrees. It is the apparent field at
  the observer's eye. The lens is traced towards the eye with parallel light, so this value is not
  used.
