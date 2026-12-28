# Camera lens, 6 elements, 100 mm, f/4.5

- lens: US2730017A/example-1
- source: US2730017A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic tele-objective having three lens composite front and
rear members". It has 6 elements with spherical surfaces only. The focal length is 100 mm at f/4.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 14.82 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.288 | 5.183 | 1.58987 / 61.2 | element 1 |
| 2 | -47.056 | 1.382 | 1.72381 / 38 | element 2 |
| 3 | 240.306 | 0.494 | air |  |
| 4 | 177.947 | 1.185 | 1.72381 / 38 | element 3 |
| 5 | 75.934 | 25.819 | air |  |
| 6 | 92.523 | 2.814 | 1.62355 / 47 | element 4 |
| 7 | -116.367 | 4.305 | air |  |
| 8 | -17.229 | 1.728 | 1.58192 / 40.8 | element 5 |
| 9 | 40.117 | 2.962 | 1.75512 / 27.5 | element 6 |
| 10 | -199.48 | 37.203 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 37.203 | mm | 0.149 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02730017-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 4: 177.947 here, 176.055 there.
