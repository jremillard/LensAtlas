# Camera lens, 6 elements, 100 mm, f/2

- lens: US2574995A/example-1
- source: US2574995A
- example: Example 1, page 4 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective consisting of three simple elements and a
cemented triplet therebehind". It has 6 elements with spherical surfaces only. The focal length is
100 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5.417 behind surface 6, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.62 | 6.4 | 1.88 / 41.1 | element 1 |
| 2 | 91.5 | 1.25 | air |  |
| 3 | 43.51 | 8.4 | 1.755 / 47.2 | element 2 |
| 4 | 131.12 | 2.83 | air |  |
| 5 | 1176.6 | 3.6 | 1.647 / 29.4 | element 3 |
| 6 | 28.6 | 10.51 | air |  |
| 7 | 1211.8 | 2.6 | 1.647 / 29.4 | element 4 |
| 8 | 44.2 | 22.5 | 1.804 / 41.8 | element 5 |
| 9 | -22.12 | 3.51 | 1.777 / 44.7 | element 6 |
| 10 | -116.39 | 63.7 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 63.7 | mm | 0.255 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02574995-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 6: 10.51 here, 16.51 there; index of
  surface 8: 1.804 here, 1.79952 there.
- The space around the stop is a little different in the Zemax file. The stop is put at the same
  fraction of the printed space.
- Field: the plots of the patent are labelled up to this angle.
