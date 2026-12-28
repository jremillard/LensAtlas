# Camera lens, 8 elements, 1 mm, f/2.8

- lens: US3740120A/table-3
- source: US3740120A
- example: Table 3 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 38
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Ernst Leitz GmbH from the patent "WIDE-ANGLE LENS". It has 8 elements with
spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 8. The lens table prints only the whole space. The Zemax file has the
  stop 0.07475 behind surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1168 | 0.0938 | 1.48914 / 70.22 | element 1 |
| 2 | 0.6502 | 0.232 | air |  |
| 3 | 2.5134 | 0.1063 | 1.67133 / 41.64 | element 2 |
| 4 | -5.1781 | 0.0036 | air |  |
| 5 | 2.6916 | 0.0659 | 1.48914 / 70.22 | element 3 |
| 6 | 0.4386 | 0.333 | air |  |
| 7 | 0.8065 | 0.2499 | 1.67341 / 46.82 | element 4 |
| 8 | 1.3128 | 0.1074 | air |  |
| 9 | 2.1461 | 0.1343 | 1.69401 / 54.48 | element 5 |
| 10 | -1.6137 | 0.1053 | air |  |
| 11 | -1.1436 | 0.0394 | 1.7918 / 25.87 | element 6 |
| 12 | 1.6062 | 0.0573 | air |  |
| 13 | -1.4697 | 0.0788 | 1.69401 / 54.48 | element 7 |
| 14 | -0.7285 | 0.0036 | air |  |
| 15 | 4.1926 | 0.1071 | 1.69401 / 54.48 | element 8 |
| 16 | -0.9818 | 1.373 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Table 3 |
| bf | paraxial focus from the last surface of the table |  | 1.373 | mm | 0.006 | printed | the lens table of Table 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003740120_Example03P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent prints index and Abbe number at the e line.
- The Zemax file is 28 times as large as the lens in the patent.
