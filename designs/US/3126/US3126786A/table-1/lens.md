# Projection lens, 2 elements, 352.81 mm, f/4.1

- lens: US3126786A/table-1
- source: US3126786A
- example: Table 1, page 4 of the PDF
- type: projection lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 352.81
- f_number: 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens from the patent "OCR SCANNED DOCUMENT". It has 2 elements with spherical surfaces
only. The focal length is 352.81 mm at f/4.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 2. The lens table prints only the whole space. The Zemax file has the
  stop 57.15 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106 | 6 | 1.523 / 58.6 | element 1 |
| 2 | 153.5 | 114.29 | air |  |
| 3 | -153.5 | 6 | 1.523 / 58.6 | element 2 |
| 4 | -106 | 283.315 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 352.81 | mm | 1.41 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US03126786-1.zmx` from the page [projectors](https://www.lens-designs.com/projectors) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
