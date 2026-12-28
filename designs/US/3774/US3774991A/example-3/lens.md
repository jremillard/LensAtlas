# Telephoto lens, 5 elements, 800 mm, f/8

- lens: US3774991A/example-3
- source: US3774991A
- example: Example 3 in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 800
- f_number: 8
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nippon Kogaku K.K. from the patent "ACHROMATIC TELEPHOTO OBJECTIVE LENS". It has
5 elements with spherical surfaces only. The focal length is 800 mm at f/8, with a half field of 3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 190 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 300 | 13 | 1.48614 | element 1 |
| 2 | -430 | 7.3 | air |  |
| 3 | -382.5 | 7.5 | 1.61266 | element 2 |
| 4 | 310 | 1.5 | air |  |
| 5 | 292 | 10 | 1.56953 | element 3 |
| 6 | -1654.4 | 435 | air |  |
| 7 | -150 | 2 | 1.51885 | element 4 |
| 8 | infinity | 5 | 1.62399 | element 5 |
| 9 | -233.27 | 241.8882 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 800 | mm | 3.2 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003774991_Example03P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
