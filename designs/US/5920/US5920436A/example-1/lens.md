# Camera lens, 9 elements, 24 mm, f/0.85

- lens: US5920436A/example-1
- source: US5920436A
- example: Example 1 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24
- f_number: 0.85
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Large-aperture lens for
low-illuminance imaging". It has 9 elements with spherical surfaces only. The focal length is 24 mm
at f/0.85, with a half field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 9. The lens table prints only the whole space. The Zemax file has the
  stop 4.5 behind surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 268.23 | 3.2 | 1.785 / 43.7 | element 1 |
| 2 | -95.04 | 0.3 | air |  |
| 3 | 26.75 | 4.9 | 1.835 / 42.7 | element 2 |
| 4 | 103.28 | 0.46 | air |  |
| 5 | 220.97 | 1.25 | 1.78472 / 25.7 | element 3 |
| 6 | 41.65 | 0.1 | air |  |
| 7 | 13.59 | 3.25 | 1.835 / 42.7 | element 4 |
| 8 | 18.12 | 1 | 1.64769 / 33.9 | element 5 |
| 9 | 9.29 | 9 | air |  |
| 10 | -11.37 | 1 | 1.84666 / 23.9 | element 6 |
| 11 | 53.35 | 5.85 | 1.883 / 40.9 | element 7 |
| 12 | -17.18 | 0.2 | air |  |
| 13 | 70.44 | 3.55 | 1.883 / 40.9 | element 8 |
| 14 | -35.35 | 0.1 | air |  |
| 15 | 23.33 | 2.9 | 1.835 / 42.7 | element 9 |
| 16 | 44.83 | 10 | air |  |
| 17 | infinity | 2.65 | 1.51633 / 64.1 |  |
| 18 | infinity | -1.5752 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.096 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US05920436-1.ZMX` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The
  printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 16: 10 here, 8.5 there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 24.1119). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
