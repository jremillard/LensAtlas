# Camera lens, 6 elements, 51.84 mm, f/1.86

- lens: US4728179A/master-lens
- source: US4728179A
- example: Master lens in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.84
- f_number: 1.86
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Rear conversion lens system". It has 6
elements with spherical surfaces only. The focal length is 51.84 mm at f/1.86.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 6.97 behind surface 5, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.79 | 4.5 | 1.78472 / 25.68 | element 1 |
| 2 | 130.283 | 0.15 | air |  |
| 3 | 21.458 | 6.59 | 1.60311 / 60.7 | element 2 |
| 4 | 349.306 | 1.3 | 1.78472 / 25.71 | element 3 |
| 5 | 14.989 | 13 | air |  |
| 6 | -15.134 | 1.65 | 1.72825 / 28.46 | element 4 |
| 7 | -490.538 | 5.6 | 1.8061 / 40.95 | element 5 |
| 8 | -20.316 | 0.15 | air |  |
| 9 | 246.577 | 3.23 | 1.8061 / 40.95 | element 6 |
| 10 | -48.685 | 37.8561 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.84 | mm | 0.207 | printed | the lens table of Master lens |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004728179_ExampleMLP.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- Field: the patent has plots only with the converter behind this lens.
