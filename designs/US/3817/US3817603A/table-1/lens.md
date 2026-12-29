# Camera lens, 6 elements, 100 mm

- lens: US3817603A/table-1
- source: US3817603A
- example: Table 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.7
- half_field_deg: 22.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "PHOTOGRAPHIC OBJECTIVE HAVING
GLASS OF A HIGH INDEX OF REFRACTION". It has 6 elements with spherical surfaces only. The focal
length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 11.23 behind surface 6, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.28 | 6.99 | 1.816 / 46.8 | element 1 |
| 2 | -16328.5 | 0.19 | air |  |
| 3 | 44.89 | 7.99 | 1.816 / 46.8 | element 2 |
| 4 | 94.93 | 5.17 | air |  |
| 5 | 205.55 | 4.73 | 1.72825 / 28.3 | element 3 |
| 6 | 34.83 | 18.98 | air |  |
| 7 | -38.37 | 4.82 | 1.6668 / 33.1 | element 4 |
| 8 | 728.12 | 9.01 | 1.816 / 46.8 | element 5 |
| 9 | -52.83 | 0.19 | air |  |
| 10 | 460.21 | 5.53 | 1.816 / 46.8 | element 6 |
| 11 | -109.11 | 71.5582 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003817603_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 0.516 times as large as the lens in the patent.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
