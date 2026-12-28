# Camera lens, 5 elements, 1 mm, f/2.8

- lens: US4170403A/example-1
- source: US4170403A
- example: Example 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Retro focus type wide angle
lens". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a
half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 0.04976 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4169 | 0.0423 | 1.5163 / 64.1 | element 1 |
| 2 | 0.4143 | 0.254 | air |  |
| 3 | 0.7614 | 0.3386 | 1.757 / 47.9 | element 2 |
| 4 | -1.339 | 0.1467 | air |  |
| 5 | -0.58 | 0.0705 | 1.7407 / 27.8 | element 3 |
| 6 | 1.4698 | 0.0372 | air |  |
| 7 | -0.8472 | 0.0592 | 1.6968 / 55.5 | element 4 |
| 8 | -0.5243 | 0.0028 | air |  |
| 9 | -13.986 | 0.0874 | 1.713 / 53.9 | element 5 |
| 10 | -0.6324 | 1.1161 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004170403_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 35 times as large as the lens in the patent.
