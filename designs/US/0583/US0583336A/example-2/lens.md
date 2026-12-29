# Camera lens, 6 elements, 1 mm, f/4

- lens: US0583336A/example-2
- source: US0583336A
- example: Example 2, page 4 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "OCR SCANNED DOCUMENT". It has 6 elements with spherical surfaces
only. The focal length is 1 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.0514 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3147 | 0.0308 | 1.57244 | element 1 |
| 2 | 1.5424 | 0.0026 | air |  |
| 3 | 0.3599 | 0.0514 | 1.57244 | element 2 |
| 4 | -0.437 | 0.0411 | 1.57631 | element 3 |
| 5 | 0.1954 | 0.1028 | air |  |
| 6 | -0.1954 | 0.0411 | 1.57631 | element 4 |
| 7 | 0.437 | 0.0514 | 1.57244 | element 5 |
| 8 | -0.3599 | 0.0026 | air |  |
| 9 | -1.5424 | 0.0308 | 1.57244 | element 6 |
| 10 | -0.3147 | 0.8121 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US00583336-2-scaled.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes)
  of lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 4: 0.0411 here, 0.0308 there; index
  of surface 4: 1.57631 here, 1.57956 there; thickness of surface 6: 0.0411 here, 0.0308 there;
  index of surface 6: 1.57631 here, 1.57956 there.
