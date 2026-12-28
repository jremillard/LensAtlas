# Camera lens, 5 elements, 1 mm, f/2.9

- lens: US2105799A/example-1
- source: US2105799A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective". It has 5 elements with spherical surfaces
only. The focal length is 1 mm at f/2.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 0.04179 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4323 | 0.05717 | 1.589 / 61.2 | element 1 |
| 2 | -12.234 | 0.00407 | air |  |
| 3 | 0.5424 | 0.0407 | 1.6375 / 56.1 | element 2 |
| 4 | 0.8521 | 0.04884 | air |  |
| 5 | -0.7238 | 0.01647 | 1.6045 / 37.8 | element 3 |
| 6 | 0.3293 | 0.08178 | air |  |
| 7 | -2.0391 | 0.02849 | 1.5145 / 54.7 | element 4 |
| 8 | 0.3905 | 0.07442 | 1.6025 / 59.5 | element 5 |
| 9 | -0.3935 | 0.8186 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.8186 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02105799-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 7: -2.0391 here, -2.12584 there.
