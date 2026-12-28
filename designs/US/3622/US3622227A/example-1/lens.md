# Camera lens, 9 elements, 1 mm, f/2.8

- lens: US3622227A/example-1
- source: US3622227A
- example: Example 1 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens from the patent "RETROFOCUS-TYPE WIDE-ANGLE CAMERA LENS". It has 9 elements with
spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 9. The lens table prints only the whole space. The Zemax file has the
  stop 0.04167 behind surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5 | 0.1125 | 1.62041 / 60.3 | element 1 |
| 2 | 0.8958 | 0.2625 | air |  |
| 3 | 3.75 | 0.2292 | 1.62041 / 60.3 | element 2 |
| 4 | -3.75 | 0.0042 | air |  |
| 5 | 1.25 | 0.1125 | 1.62041 / 60.3 | element 3 |
| 6 | 0.4583 | 0.4083 | air |  |
| 7 | 1.0521 | 0.1667 | 1.62004 / 36.3 | element 4 |
| 8 | -0.7742 | 0.125 | 1.51823 / 59 | element 5 |
| 9 | -1.4542 | 0.1042 | air |  |
| 10 | -3.5417 | 0.2208 | 1.7847 / 11 | element 6 |
| 11 | 1.35 | 0.0979 | air |  |
| 12 | -5 | 0.0417 | 1.7847 / 26.1 | element 7 |
| 13 | 1.1729 | 0.225 | 1.62041 / 60.3 | element 8 |
| 14 | -0.8333 | 0.0042 | air |  |
| 15 | 8 | 0.1458 | 1.744 / 44.9 | element 9 |
| 16 | -1.9423 | 1.5597 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 1.5597 | mm | 0.00624 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003622227_Example01_Tale14.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 13: 1.1729 here, 1.18733 there.
- The Zemax file is 24 times as large as the lens in the patent.
