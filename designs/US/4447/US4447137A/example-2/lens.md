# Telephoto lens, 7 elements, 135 mm, f/1.8

- lens: US4447137A/example-2
- source: US4447137A
- example: Example 2 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135
- f_number: 1.8
- half_field_deg: 9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Large-aperture telephoto
lens". It has 7 elements with spherical surfaces only. The focal length is 135 mm at f/1.8, with a
half field of 9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 17.19 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.398 | 12.9 | 1.62041 / 60.3 | element 1 |
| 2 | 4020.868 | 0.1 | air |  |
| 3 | 52.33 | 4.82 | 1.72342 / 37.9 | element 2 |
| 4 | 31.309 | 15 | 1.6968 / 55.5 | element 3 |
| 5 | 94.161 | 4.05 | air |  |
| 6 | 461.054 | 8.17 | 1.6727 / 32.1 | element 4 |
| 7 | 30.267 | 34.38 | air |  |
| 8 | -41.362 | 4.37 | 1.70154 / 41.2 | element 5 |
| 9 | -40.027 | 6.87 | air |  |
| 10 | 71.985 | 4.05 | 1.72 / 46 | element 6 |
| 11 | 143.722 | 4 | air |  |
| 12 | 248.646 | 4 | 1.7 / 48.1 | element 7 |
| 13 | 1506.638 | 40.7543 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135 | mm | 0.54 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004447137_Example02P.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
