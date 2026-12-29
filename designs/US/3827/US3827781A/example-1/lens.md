# Camera lens, 6 elements, 100 mm, f/6

- lens: US3827781A/example-1
- source: US3827781A
- example: Example 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 6
- half_field_deg: 2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Company Limited from the patent "SUPER TELEPHOTO LENS SYSTEM HAVING
A SMALL TELEPHOTO RATIO". It has 6 elements with spherical surfaces only. The focal length is 100 mm
at f/6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 18.31 behind surface 7, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.684 | 2.504 | 1.48749 / 70.1 | element 1 |
| 2 | -86.122 | 5.587 | air |  |
| 3 | -76.806 | 1.002 | 1.80452 / 39.6 | element 2 |
| 4 | 189.665 | 0.2 | air |  |
| 5 | 23.362 | 2.337 | 1.48749 / 70.1 | element 3 |
| 6 | -54.291 | 0.835 | 1.6134 / 43.8 | element 4 |
| 7 | 61.567 | 33.643 | air |  |
| 8 | -12.274 | 0.584 | 1.713 / 54 | element 5 |
| 9 | 42.912 | 1.002 | 1.69895 / 30.1 | element 6 |
| 10 | -24.038 | 22.37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003827781_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 6 times as large as the lens in the patent.
- Field: the plots of the patent are labelled up to this angle.
