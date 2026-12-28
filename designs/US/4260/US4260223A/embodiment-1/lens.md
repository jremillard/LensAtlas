# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US4260223A/embodiment-1
- source: US4260223A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 21.46
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Lens system for photographing objects from
infinity to a very short distance". It has 6 elements with spherical surfaces only. The focal length
is 100 mm at f/2.8, with a half field of 21.46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 7.484 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.46 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.082 | 6.818 | 1.77279 / 49.4 | element 1 |
| 2 | -1091.818 | 0.182 | air |  |
| 3 | 34.545 | 6.818 | 1.713 / 53.9 | element 2 |
| 4 | 57.109 | 1.909 | air |  |
| 5 | 163.636 | 1.909 | 1.61293 / 36.9 | element 3 |
| 6 | 29.252 | 13.301 | air |  |
| 7 | -40.555 | 1.909 | 1.69895 / 30 | element 4 |
| 8 | 545.455 | 14.636 | 1.74443 / 49.4 | element 5 |
| 9 | -45.455 | 0.182 | air |  |
| 10 | 345.538 | 6.818 | 1.79668 / 45.4 | element 6 |
| 11 | -225.162 | 77.1934 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004260223_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- An AI read the variable spaces from the text of the patent.
- The Zemax file is 0.55 times as large as the lens in the patent.
