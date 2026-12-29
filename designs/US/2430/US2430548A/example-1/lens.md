# Camera lens, 6 elements, 100 mm, f/4

- lens: US2430548A/example-1
- source: US2430548A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Camera objective lenses". It has 6 elements with spherical surfaces
only. The focal length is 100 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 2.236 behind surface 5, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34 | 3.28 | 1.804 / 41.6 | element 1 |
| 2 | 65.1 | 2.79 | air |  |
| 3 | 27 | 4.35 | 1.498 / 67 | element 2 |
| 4 | -143.4 | 2.14 | 1.617 / 38.5 | element 3 |
| 5 | 19.9 | 8.2 | air |  |
| 6 | -43.4 | 1.81 | 1.541 / 47.5 | element 4 |
| 7 | 41 | 3.61 | 1.734 / 51.1 | element 5 |
| 8 | -62.7 | 0.66 | air |  |
| 9 | -77.6 | 5.09 | 1.804 / 41.6 | element 6 |
| 10 | -54.4 | 79 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 79 | mm | 0.316 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02430548-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 99.33. The Zemax file
  has the same table, so the number in the patent is doubtful or rounded.
- The Zemax file differs from the patent: index of surface 1: 1.804 here, 1.79952 there; index of
  surface 4: 1.617 here, 1.62045 there; thickness of surface 5: 8.2 here, 5.49997 there; index of
  surface 9: 1.804 here, 1.79952 there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 99.3296), `bf`
  (calculated 78.4035). A number in the table or the printed value may be misprinted, or it is
  rounded differently.
- The space around the stop is a little different in the Zemax file. The stop is put at the same
  fraction of the printed space.
- Field: the text says that the lens covers a field of ±28 degrees.
