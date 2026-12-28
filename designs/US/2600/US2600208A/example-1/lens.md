# Telephoto lens, 5 elements, 1 mm, f/2.6

- lens: US2600208A/example-1
- source: US2600208A
- example: Example 1 (the only one), page 3 of the PDF
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.6
- half_field_deg: 10
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens from the patent "Four component objectives with second component a convergent
cemented doublet having a dispersive internal contact surface". It has 5 elements with spherical
surfaces only. The focal length is 1 mm at f/2.6, with a half field of 10 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 0.04 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4902 | 0.078 | 1.589 / 61.2 | element 1 |
| 2 | 7.692 | 0.001 | air |  |
| 3 | 0.3876 | 0.14 | 1.589 / 61.2 | element 2 |
| 4 | -1.1111 | 0.04 | 1.667 / 35.6 | element 3 |
| 5 | 0.4351 | 0.037 | air |  |
| 6 | -1.8519 | 0.027 | 1.7 / 30.3 | element 4 |
| 7 | 0.3175 | 0.07 | air |  |
| 8 | 1.1765 | 0.057 | 1.717 / 29.4 | element 5 |
| 9 | -0.6297 | 0.566 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.566 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02600208-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 6: 1.7 here, 1.7 there.
