# Eyepiece, 3 elements, 66.08 mm

- lens: US7924507B2/embodiment-1
- source: US7924507B2
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 66.08
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Nikon Corporation from the patent "Eyepiece lens and optical instrument comprising
same". It has 3 elements and 2 aspheric surfaces. The focal length is 66.08 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 16.6 in front of surface 1, as printed in the patent.
- Entrance pupil diameter 16.
- Field: image heights up to 13.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.1434 | 2 | 1.49108 / 57.57 | element 1, asphere |
| 2 | 86.644 | 9.7 | air |  |
| 3 | 24.0409 | 6.8 | 1.5247 / 56.24 | element 2, conic |
| 4 | -16.7555 | 0.6 | air | asphere |
| 5 | -41.2059 | 2 | 1.58276 / 30.34 | element 3 |
| 6 | 109.9112 | 84.5669 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 1 | -0.3766 | -1.3031E-07 |
| 3 | -2.9588 | 0 |
| 4 | -1.3535 | 5.2897E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 66.08 | mm | 0.264 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07924507-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d2 = 9.7, 9, 5.6; d4 = 0.6, 1.3, 4.7.
- Field: the plots of the patent are labelled up to this height, half of the printed field number of
  27.
- Aperture: the text prints this diameter for the pupil at the observer's eye. The lens is traced
  from the eye.
