# Camera lens, 6 elements, 1 mm, f/2

- lens: US3043193A/example-1
- source: US3043193A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective". It has 6 elements with spherical surfaces
only. The focal length is 1 mm at f/2, with a half field of 18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.1463 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.65859 | 0.07902 | 1.69042 / 54.8 | element 1 |
| 2 | 1.60723 | 0.00198 | air |  |
| 3 | 0.3839 | 0.13433 | 1.61154 / 58.86 | element 2 |
| 4 | 12.49388 | 0.03556 | 1.58495 / 40.65 | element 3 |
| 5 | 0.25286 | 0.29633 | air |  |
| 6 | -0.30937 | 0.03951 | 1.67718 / 32.26 | element 4 |
| 7 | -2.38763 | 0.10668 | 1.69042 / 54.8 | element 5 |
| 8 | -0.41256 | 0.00198 | air |  |
| 9 | 1.88293 | 0.13433 | 1.69042 / 54.8 | element 6 |
| 10 | -0.89091 | 0.604 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.604 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US03043193-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 4: 1.58495 here, 1.58144 there; index of
  surface 6: 1.67718 here, 1.6727 there.
