# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4057330A/example-2
- source: US4057330A
- example: Example 2 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 9.05
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Lens system having large relative aperture and
long focus". It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5 behind surface 7, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.63 | 5.407 | 1.62041 / 60.3 | element 1 |
| 2 | 300.296 | 0.444 | air |  |
| 3 | 28.778 | 9.63 | 1.62041 / 60.3 | element 2 |
| 4 | 61.593 | 2.074 | air |  |
| 5 | 157.876 | 3.481 | 1.7847 / 26.1 | element 3 |
| 6 | -58.637 | 1.111 | 1.74 / 28.2 | element 4 |
| 7 | 19.616 | 25.704 | air |  |
| 8 | 62.222 | 1.63 | 1.72825 / 28.3 | element 5 |
| 9 | 186.713 | 44.0867 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004057330_Example02P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 100.01. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- The Zemax file is 1.35 times as large as the lens in the patent.
- Field: the plots of the patent are labelled up to this angle.
