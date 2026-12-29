# Camera lens, 10 elements, 200 mm, f/2

- lens: US4176913A/example-2
- source: US4176913A
- example: Example 2 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- f_number: 2
- half_field_deg: 6.16
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Telephoto lens with large relative aperture".
It has 10 elements with spherical surfaces only. The focal length is 200 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 11.1 behind surface 16, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.16 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 14 | 1.50032 / 81.9 | element 1 |
| 2 | -540 | 0.3 | air |  |
| 3 | 112.869 | 15.5 | 1.50032 / 81.9 | element 2 |
| 4 | -600 | 0.65 | air |  |
| 5 | -480 | 5 | 1.7552 / 27.5 | element 3 |
| 6 | 431.735 | 41.201 | air |  |
| 7 | -386 | 7.5 | 1.79504 / 28.4 | element 4 |
| 8 | -125 | 2.6 | 1.4645 / 65.8 | element 5 |
| 9 | 286.185 | 21.5 | air |  |
| 10 | -161.181 | 3.4 | 1.4645 / 65.8 | element 6 |
| 11 | 67.815 | 22.912 | air |  |
| 12 | 171 | 6.5 | 1.6935 / 53.6 | element 7 |
| 13 | -131.975 | 2 | air |  |
| 14 | -213 | 2 | 1.59507 / 35.6 | element 8 |
| 15 | 61 | 11 | 1.6968 / 55.6 | element 9 |
| 16 | -193.237 | 22 | air |  |
| 17 | -130 | 3 | 1.4645 / 65.8 | element 10 |
| 18 | -311.705 | 63.5967 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004176913_Example02_Tale31.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 10: 161.181 here, 161.2 there.
- Field: the plots of the patent are labelled up to this angle.
