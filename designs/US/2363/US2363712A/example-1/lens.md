# Camera lens, 5 elements, 1 mm, f/2.5

- lens: US2363712A/example-1
- source: US2363712A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 5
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

A camera lens from the patent "Optical objective". It has 5 elements with spherical surfaces only.
The focal length is 1 mm at f/2.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 0.0216 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6433 | 0.0578 | 1.644 / 48.3 | element 1 |
| 2 | 1.69 | 0 | air |  |
| 3 | 0.3707 | 0.0852 | 1.613 / 53.3 | element 2 |
| 4 | 1.469 | 0.0416 | air |  |
| 5 | -2.444 | 0.0152 | 1.652 / 33.5 | element 3 |
| 6 | 0.413 | 0.0406 | air |  |
| 7 | 2.93 | 0.0155 | 1.641 / 29.9 | element 4 |
| 8 | 0.4512 | 0.066 | air |  |
| 9 | 0.852 | 0.0568 | 1.644 / 48.3 | element 5 |
| 10 | -0.5847 | 0.7477 | air | to the image |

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
  `US02363712-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 3: 1.613 here, 1.6172 there; index of
  surface 5: 1.652 here, 1.65446 there.
