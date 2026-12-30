# Eyepiece, 4 elements, 15.06 mm

- lens: US6011655A/embodiment-1
- source: US6011655A
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.06
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Eyepiece". It has 4 elements and
one aspheric surface. The focal length is 15.06 mm, with an apparent half field of 24 degrees.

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
| 1 | 21.25 | 5.92 | 1.49175 / 57.4 | element 1 |
| 2 | -11.117 | 0.91 | air | asphere |
| 3 | -10.503 | 1.5 | 1.58547 / 29.9 | element 2 |
| 4 | 26.766 | 0.4 | air |  |
| 5 | 29.109 | 6.1 | 1.49176 / 57.4 | element 3 |
| 6 | -15.25 | 0.5 | air |  |
| 7 | 22.838 | 3.5 | 1.60311 / 60.7 | element 4 |
| 8 | -43.779 | 9.7049 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -1 | 2.6581E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.06 | mm | 0.0602 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 2, K. The table gives 1, and this file uses -1 (another sign). Of all
  changes of one number it makes the picture sharpest: the blur on the axis is about 7 times
  smaller, and over the field 1.4 times.
- A program found the lens in the text of the patent with the help of the Zemax file
  `US06011655-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Stop: the pupil is at the observer's eye, 13 behind surface 8 as printed in the patent. The lens
  is traced towards the eye with parallel light, so this place is not used.
- Field: the patent gives a half angle of 24 degrees. It is the apparent field at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
