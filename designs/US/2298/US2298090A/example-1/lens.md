# Camera lens, 3 elements, 1 mm, f/2.5

- lens: US2298090A/example-1
- source: US2298090A
- example: Example 1, page 2 of the PDF
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Optical objective". It has 3 elements with spherical surfaces only.
The focal length is 1 mm at f/2.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 2. The lens table prints only the whole space. The Zemax file has the
  stop 0.02264 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.346 | 0.109 | 1.574 / 57.5 | element 1 |
| 2 | infinity | 0.11 | air |  |
| 3 | -0.6443 | 0.031 | 1.697 / 30.7 | element 2 |
| 4 | 0.3571 | 0.11 | air |  |
| 5 | 1.205 | 0.085 | 1.901 / 42.5 | element 3 |
| 6 | -0.7364 | 0.7285 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02298090-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 3: 1.697 here, 1.69895 there; index of
  surface 5: 1.901 here, 1.883 there.
