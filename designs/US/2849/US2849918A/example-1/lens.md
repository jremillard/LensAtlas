# Camera lens, 6 elements, 1 mm, f/3.5

- lens: US2849918A/example-1
- source: US2849918A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective". It has 6 elements with spherical surfaces
only. The focal length is 1 mm at f/3.5, with a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.05123 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.724739 | 0.22496 | 1.47069 / 67.2 | element 1 |
| 2 | 0.301266 | 0.09982 | air |  |
| 3 | 0.618629 | 0.17491 | 1.744 / 44.7 | element 2 |
| 4 | -0.618629 | 0.08731 | 1.53256 / 46 | element 3 |
| 5 | 0.886507 | 0.10125 | air |  |
| 6 | -0.491383 | 0.02503 | 1.72151 / 29.3 | element 4 |
| 7 | 0.528048 | 0.15358 | 1.66672 / 48.4 | element 5 |
| 8 | -0.520511 | 0.00284 | air |  |
| 9 | -1.92832 | 0.06257 | 1.744 / 44.7 | element 6 |
| 10 | -0.584018 | 1.0061 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 1.0061 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02849918-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 1: 0.724739 here, 0.71542 there; index
  of surface 1: 1.47069 here, 1.47401 there.
