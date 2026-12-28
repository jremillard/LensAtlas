# Camera lens, 8 elements, 1 mm, f/2

- lens: US4553823A/embodiment-1
- source: US4553823A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 22.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Large relative aperture objective lens". It
has 8 elements with spherical surfaces only. The focal length is 1 mm at f/2, with a half field of
22.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 0.08 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4306 | 0.0638 | 1.7725 / 49.6 | element 1 |
| 2 | -5.8384 | 0.003 | air |  |
| 3 | 0.4423 | 0.0876 | 1.79952 / 42.2 | element 2 |
| 4 | 0.8928 | 0.0155 | air |  |
| 5 | 2.4975 | 0.0597 | 1.69895 / 30.1 | element 3 |
| 6 | 0.3489 | 0.1699 | air |  |
| 7 | -0.3137 | 0.0309 | 1.6727 / 32.1 | element 4 |
| 8 | -0.8855 | 0.0633 | 1.7725 / 49.6 | element 5 |
| 9 | -0.4636 | 0.0031 | air |  |
| 10 | -2.2632 | 0.0453 | 1.7725 / 49.6 | element 6 |
| 11 | -0.5787 | 0.0031 | air |  |
| 12 | -1.6914 | 0.0329 | 1.56873 / 63.1 | element 7 |
| 13 | -0.7423 | 0.0252 | 1.69895 / 30.1 | element 8 |
| 14 | -0.9305 | 0.7543 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04553823-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
- The Zemax file is 52 times as large as the lens in the patent.
