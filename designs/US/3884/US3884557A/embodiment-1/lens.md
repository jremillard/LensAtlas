# Camera lens, 5 elements, 51.78 mm

- lens: US3884557A/embodiment-1
- source: US3884557A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.78
- f_number: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Macrolens". It has 5 elements with
spherical surfaces only. The focal length is 51.78 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5.25 behind surface 5, from the Zemax file. The patent prints only the whole space.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 21.63.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.549 | 4.13 | 1.72 / 43.7 | element 1 |
| 2 | 47.203 | 0.25 | air |  |
| 3 | 14.356 | 4.26 | 1.67003 / 47.25 | element 2 |
| 4 | 70.08 | 1.3 | 1.6727 / 32.1 | element 3 |
| 5 | 9.613 | 10.9 | air |  |
| 6 | -10.177 | 1.54 | 1.76182 / 26.55 | element 4 |
| 7 | -13.869 | 0.2 | air |  |
| 8 | -54.008 | 3.66 | 1.67 / 57.33 | element 5 |
| 9 | -15.167 | 37.1487 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.78 | mm | 0.207 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003884557_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with a numerical aperture of 0.013, for a near
  object.
