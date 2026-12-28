# Camera lens, 4 elements, 100 mm, f/2.8

- lens: US4303314A/embodiment-1
- source: US4303314A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Compact telephoto lens". It has 4 elements with
spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 7.2 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41 | 5.3 | 1.61272 / 58.6 | element 1 |
| 2 | 298.19 | 0.75 | air |  |
| 3 | 29.92 | 9.8 | 1.62041 / 60.3 | element 2 |
| 4 | 71.72 | 1.8 | air |  |
| 5 | 149.221 | 4.5 | 1.71736 / 29.5 | element 3 |
| 6 | 19.836 | 29.4 | air |  |
| 7 | 71 | 2 | 1.74077 / 27.7 | element 4 |
| 8 | 227.07 | 40.2504 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004303314_Example01_Tale80.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file differs from the patent: radius of surface 6: 19.836 here, 19.84 there.
