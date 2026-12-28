# Camera lens, 4 elements, 1 mm, f/5.5

- lens: US2810322A/example-1
- source: US2810322A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic tele-objective". It has 4 elements with spherical
surfaces only. The focal length is 1 mm at f/5.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 0.1421 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.1889 | 0.06634 | 1.523 / 59.6 | element 1 |
| 2 | -0.4733 | 0.00203 | air |  |
| 3 | -0.468 | 0.01156 | 1.64769 / 33.9 | element 2 |
| 4 | 0.6255 | 0.22206 | air |  |
| 5 | -0.1103 | 0.01051 | 1.523 / 59.6 | element 3 |
| 6 | -0.2013 | 0.02662 | 1.6727 / 32.2 | element 4 |
| 7 | -0.1686 | 0.5085 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02810322-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 5: 1.523 here, 1.51823 there.
