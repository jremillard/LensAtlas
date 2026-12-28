# Camera lens, 3 elements, 1 mm, f/2.8

- lens: US2731884A/table-1
- source: US2731884A
- example: Table 1, page 2 of the PDF
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "OCR SCANNED DOCUMENT". It has 3 elements with spherical surfaces
only. The focal length is 1 mm at f/2.8, with a half field of 22.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 0.05418 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.43818 | 0.0625 | 1.69086 / 54.7 | element 1 |
| 2 | infinity | 0.11786 | air |  |
| 3 | -0.543 | 0.01659 | 1.68734 / 31.3 | element 2 |
| 4 | 0.44599 | 0.10417 | air |  |
| 5 | 3.08335 | 0.06057 | 1.71683 / 47.9 | element 3 |
| 6 | -0.4348 | 0.8179 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02731884-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 3: 1.68734 here, 1.68893 there.
