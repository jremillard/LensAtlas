# Camera lens, 5 elements, 1 mm, f/2.9

- lens: US3994576A/example-1
- source: US3994576A
- example: Example 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.9
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Carl Zeiss-Stiftung from the patent "Objective lens system with five elements". It
has 5 elements with spherical surfaces only. The focal length is 1 mm at f/2.9, with a half field of
25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 0.05339 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.39 | 0.09 | 1.681 | element 1 |
| 2 | 0.91453 | 0.0014 | air |  |
| 3 | 0.3515 | 0.07 | 1.72 | element 2 |
| 4 | 0.70339 | 0.02844 | air |  |
| 5 | 2.35386 | 0.02055 | 1.785 | element 3 |
| 6 | 0.25217 | 0.10163 | air |  |
| 7 | 2.50017 | 0.028999 | 1.638 | element 4 |
| 8 | 0.32 | 0.115965 | 1.744 / 24 | element 5 |
| 9 | -1.135 | 0.6341 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.6341 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003994576_Example01P.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file is 46 times as large as the lens in the patent.
