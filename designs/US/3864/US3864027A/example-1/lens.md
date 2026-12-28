# Telephoto lens, 5 elements, 1 mm, f/6.3

- lens: US3864027A/example-1
- source: US3864027A
- example: Example 1 in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.3
- half_field_deg: 3.08
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Optical Company Limited from the patent "TELEPHOTO LENS SYSTEM HAVING
SMALL OVERALL LENGTH". It has 5 elements with spherical surfaces only. The focal length is 1 mm at
f/6.3, with a half field of 3.08 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 0.2435 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.0833 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.22205 | 0.02996 | 1.48749 / 70.1 | element 1 |
| 2 | -0.41049 | 0.02693 | air |  |
| 3 | -0.31939 | 0.01864 | 1.7495 / 35.2 | element 2 |
| 4 | -1.0941 | 0.00506 | air |  |
| 5 | -1.72402 | 0.02122 | 1.5927 / 35.6 | element 3 |
| 6 | infinity | 0.35601 | air |  |
| 7 | -0.12905 | 0.00917 | 1.651 / 56.2 | element 4 |
| 8 | 5.90492 | 0.02928 | air |  |
| 9 | 1.26755 | 0.01305 | 1.60342 / 38 | element 5 |
| 10 | -0.24132 | 0.2416 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003864027_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 400 times as large as the lens in the patent.
