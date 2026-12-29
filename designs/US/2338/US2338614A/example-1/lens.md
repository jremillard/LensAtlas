# Camera lens, 4 elements, 100 mm, f/4.5

- lens: US2338614A/example-1
- source: US2338614A
- example: Example 1 (the only one), page 4 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Lens". It has 4 elements with spherical surfaces only. The focal
length is 100 mm at f/4.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.2 behind surface 4, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.2 | 5.8 | 1.744 / 45.8 | element 1 |
| 2 | -133.7 | 1.4 | air |  |
| 3 | -64.9 | 1.5 | 1.629 / 35.3 | element 2 |
| 4 | 38.6 | 5.2 | air |  |
| 5 | -60.3 | 1.5 | 1.629 / 35.3 | element 3 |
| 6 | 48 | 1.5 | air |  |
| 7 | 77.8 | 5.8 | 1.744 / 45.8 | element 4 |
| 8 | -39.8 | 89.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 89.2 | mm | 0.357 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02338614-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 100.98. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- The Zemax file differs from the patent: index of surface 3: 1.629 here, 1.60342 or 1.62588 or
  1.62588 there; index of surface 5: 1.629 here, 1.60342 or 1.62588 or 1.62588 there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 100.978), `bf`
  (calculated 90.2219). A number in the table or the printed value may be misprinted, or it is
  rounded differently.
- Field: the plots of the patent are labelled up to this angle.
