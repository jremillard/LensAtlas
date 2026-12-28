# Camera lens, 8 elements, 100 mm, f/5.2

- lens: US7791825B2/table-3
- source: US7791825B2
- example: Table 3 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 5.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Jos. Schneider Optische Werke GmbH from the patent "Macro objective". It has 8
elements with spherical surfaces only. The focal length is 100 mm at f/5.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 277.72586 from surface 1.
- Stop: 7.37553 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.2957 | 3.361 | 1.88298688 / 40.76 | element 1 |
| 2 | 103.3874 | 0.2 | air |  |
| 3 | 40.0797 | 3.8298 | 1.61336019 / 44.49 | element 2 |
| 4 | 21.5114 | 0.428354 | air |  |
| 5 | 22.33 | 4.3541 | 1.5923998 / 68.4 | element 3 |
| 6 | -532.7755 | 1.379 | 1.6377497 / 42.41 | element 4 |
| 7 | 25.5872 | 13.536986 | air |  |
| 8 | -25.5872 | 1.379 | 1.6377497 / 42.41 | element 5 |
| 9 | 532.7755 | 4.3541 | 1.5923998 / 68.4 | element 6 |
| 10 | -22.33 | 1.642433 | air |  |
| 11 | -21.5114 | 3.8298 | 1.61336019 / 44.49 | element 7 |
| 12 | -40.0797 | 0.2 | air |  |
| 13 | -103.3874 | 3.361 | 1.88298688 / 40.76 | element 8 |
| 14 | -40.2957 | 126.90085 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100.00023 | mm | 0.4 | printed | the lens table of Table 3 |
| bf | paraxial focus from the last surface of the table |  | 126.90085 | mm | 0.508 | printed | the lens table of Table 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US07791825-1.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The
  printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 76.9244). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
