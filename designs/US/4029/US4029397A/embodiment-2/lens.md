# Camera lens, 12 elements, 100 mm

- lens: US4029397A/embodiment-2
- source: US4029397A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 50.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Retrofocus-type wide-angle photographic
lens system". It has 12 elements with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 7.745 behind surface 13, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 569.68 | 18.66 | 1.834 / 37.19 | element 1 |
| 2 | 1312.9 | 1.1 | air |  |
| 3 | 172.2 | 8.78 | 1.67 / 57.33 | element 2 |
| 4 | 69.51 | 26.89 | air |  |
| 5 | 178.55 | 8.67 | 1.67 / 57.33 | element 3 |
| 6 | 99.74 | 23.27 | air |  |
| 7 | 426.56 | 23.33 | 1.804 / 46.57 | element 4 |
| 8 | -2013.62 | 1.1 | air |  |
| 9 | 106.36 | 5.49 | 1.6968 / 55.62 | element 5 |
| 10 | 56.06 | 9.93 | air |  |
| 11 | 149.21 | 5.49 | 1.6968 / 55.62 | element 6 |
| 12 | 52.82 | 45.39 | 1.5927 / 35.24 | element 7 |
| 13 | 2175.7 | 15.49 | air |  |
| 14 | 873.97 | 32.93 | 1.64 / 60.25 | element 8 |
| 15 | -75.3 | 5.49 | 1.51454 / 54.69 | element 9 |
| 16 | -108.45 | 12.07 | air |  |
| 17 | -186.6 | 5.49 | 1.80518 / 25.43 | element 10 |
| 18 | 229.47 | 5.49 | air |  |
| 19 | -5246.59 | 13.72 | 1.618 / 63.38 | element 11 |
| 20 | -98.06 | 0.82 | air |  |
| 21 | -260.05 | 12.35 | 1.618 / 63.38 | element 12 |
| 22 | -109.93 | 216.5048 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US004029397_Example02P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 100.87. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 100.869). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- Field: the plots of the patent are labelled up to 50°54'.
- Aperture: the plots of the patent are labelled with this F-number.
