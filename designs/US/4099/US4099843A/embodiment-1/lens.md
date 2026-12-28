# Camera lens, 7 elements, 100 mm

- lens: US4099843A/embodiment-1
- source: US4099843A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Compact large-aperture photographic lens
system with long back focal length". It has 7 elements with spherical surfaces only. The focal
length is 100 mm, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 17 behind surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.851 | 10.61 | 1.834 / 37.19 | element 1 |
| 2 | 546.619 | 0.19 | air |  |
| 3 | 55.369 | 11.25 | 1.8044 / 39.62 | element 2 |
| 4 | 95.056 | 4 | air |  |
| 5 | 158.146 | 2.61 | 1.7847 / 26.22 | element 3 |
| 6 | 36.59 | 34.02 | air |  |
| 7 | -33.822 | 2.88 | 1.84666 / 23.9 | element 4 |
| 8 | -82.077 | 13.17 | 1.734 / 51.52 | element 5 |
| 9 | -48.055 | 0.19 | air |  |
| 10 | -285.232 | 11.72 | 1.734 / 51.52 | element 6 |
| 11 | -64.922 | 0.19 | air |  |
| 12 | 157.079 | 6.73 | 1.734 / 51.52 | element 7 |
| 13 | -910.494 | 72.0297 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04099843-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 99.263. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 99.2631). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The Zemax file is 0.55 times as large as the lens in the patent.
