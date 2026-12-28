# Telephoto lens, 5 elements, 100 mm, f/2.8

- lens: US4214816A/embodiment-1
- source: US4214816A
- example: Embodiment 1 in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 9
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Minolta Camera Kabushiki Kaisha from the patent "High speed telephoto lens
system". It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a
half field of 9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 8. The lens table prints only the whole space. The Zemax file has the
  stop 6.522 behind surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.68 | 5.2 | 1.6073 / 59.5 | element 1 |
| 2 | 453.8 | 0.23 | air |  |
| 3 | 33.59 | 5.2 | 1.67 / 57.1 | element 2 |
| 4 | 79.52 | 1.7 | air |  |
| 5 | 188.42 | 4.3 | 1.6727 / 32.2 | element 3 |
| 6 | 103 | 2.8 | air |  |
| 7 | 113.9 | 5.5 | 1.7552 / 27.5 | element 4 |
| 8 | 20.18 | 24.3 | air |  |
| 9 | 65.15 | 1.8 | 1.8052 / 25.4 | element 5 |
| 10 | 211.9 | 41.2474 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US004214816_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
