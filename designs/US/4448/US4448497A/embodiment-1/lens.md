# Camera lens, 7 elements, 100 mm, f/1.4

- lens: US4448497A/embodiment-1
- source: US4448497A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Great aperture ratio lens". It has 7 elements
with spherical surfaces only. The focal length is 100 mm at f/1.4, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 15.31 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.36 | 9.8837 | 1.79668 / 45.5 | element 1 |
| 2 | 469.477 | 0.1938 | air |  |
| 3 | 50.297 | 9.1085 | 1.77279 / 49.4 | element 2 |
| 4 | 74.376 | 2.9457 | air |  |
| 5 | 138.143 | 2.3256 | 1.6727 / 32.2 | element 3 |
| 6 | 34.326 | 29.0698 | air |  |
| 7 | -34.407 | 1.938 | 1.74 / 28.3 | element 4 |
| 8 | -2906.977 | 12.4031 | 1.77279 / 49.4 | element 5 |
| 9 | -59.047 | 0.3876 | air |  |
| 10 | -150.021 | 8.3333 | 1.78797 / 47.5 | element 6 |
| 11 | -57.89 | 0.1938 | air |  |
| 12 | 284.63 | 5.0388 | 1.78797 / 47.5 | element 7 |
| 13 | -253.217 | 74.1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 74.1 | mm | 0.296 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004448497_Example01P.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file differs from the patent: radius of surface 1: 78.36 here, 78.3528 there; radius of
  surface 3: 50.297 here, 50.2907 there; radius of surface 6: 34.326 here, 34.3217 there; radius of
  surface 7: 34.407 here, 34.3992 there.
- The Zemax file is 0.516 times as large as the lens in the patent.
- The site has the same lens a second time: `US04448497-1.zmx`.
