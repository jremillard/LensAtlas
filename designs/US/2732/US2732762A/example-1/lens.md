# Camera lens, 4 elements, 100 mm, f/2.8

- lens: US2732762A/example-1
- source: US2732762A
- example: Example 1, page 2 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "OCR SCANNED DOCUMENT". It has 4 elements with spherical surfaces
only. The focal length is 100 mm at f/2.8, with a half field of 26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 4.4 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.24 | 10.2 | 1.69467 / 55 | element 1 |
| 2 | 1496.2 | 6 | air |  |
| 3 | -76.08 | 2.8 | 1.62588 / 35.6 | element 2 |
| 4 | 33.47 | 7.4 | air |  |
| 5 | -668.34 | 2.3 | 1.52944 / 51.8 | element 3 |
| 6 | 40.39 | 9.5 | 1.69467 / 55 | element 4 |
| 7 | -51.58 | 81.4983 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02732762-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 100.64. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- The Zemax file differs from the patent: index of surface 1: 1.69467 here, 1.6968 there; thickness
  of surface 4: 7.4 here, 6.39995 there; index of surface 6: 1.69467 here, 1.6968 there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 100.637). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
