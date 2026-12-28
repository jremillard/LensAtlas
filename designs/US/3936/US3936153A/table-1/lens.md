# Camera lens, 5 elements, 1 mm, f/2.8

- lens: US3936153A/table-1
- source: US3936153A
- example: Table 1 in text.md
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

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Retrofocus type objective lens
system". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a
half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 0.1661 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3437 | 0.0441 | 1.5714 / 53 | element 1 |
| 2 | 0.4709 | 0.3538 | air |  |
| 3 | 0.6206 | 0.28 | 1.6583 / 58.5 | element 2 |
| 4 | -1.8643 | 0.3182 | air |  |
| 5 | -0.4012 | 0.0379 | 1.6889 / 31.2 | element 3 |
| 6 | 2.393 | 0.0283 | air |  |
| 7 | -1.4595 | 0.067 | 1.72 / 50.3 | element 4 |
| 8 | -0.4496 | 0.0029 | air |  |
| 9 | 2.4019 | 0.068 | 1.6204 / 60.3 | element 5 |
| 10 | -1.1931 | 1.06 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Table 1 |
| bf | paraxial focus from the last surface of the table |  | 1.06 | mm | 0.006 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003936153_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 35 times as large as the lens in the patent.
