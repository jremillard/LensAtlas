# Camera lens, 9 elements, 1 mm, f/2

- lens: US3748022A/example-1
- source: US3748022A
- example: Example 1 (the only one), page 4 of the PDF
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "REVERSE TELEPHOTO TYPE LENS PREVENTED FROM
THE DETERIORATION OF IMAGE AT THE TIME OF CLOSE SHOT". It has 9 elements with spherical surfaces
only. The focal length is 1 mm at f/2, with a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 10. The lens table prints only the whole space. The Zemax file has the
  stop 0.05267 behind surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.776 | 0.0975 | 1.697 / 48.5 | element 1 |
| 2 | -3.231 | 0.0028 | air |  |
| 3 | 1.816 | 0.0418 | 1.51633 / 64 | element 2 |
| 4 | 0.4944 | 0.3462 | air |  |
| 5 | -0.9749 | 0.0972 | 1.70154 / 41.1 | element 3 |
| 6 | -1.082 | 0.0029 | air |  |
| 7 | 1.072 | 0.096 | 1.7 / 48 | element 4 |
| 8 | 15.83 | 0.0419 | air |  |
| 9 | 1.333 | 0.289 | 1.7737 / 49.2 | element 5 |
| 10 | 124.1 | 0.1541 | air |  |
| 11 | -3.877 | 0.0279 | 1.76182 / 26.5 | element 6 |
| 12 | 0.8554 | 0.0905 | air |  |
| 13 | -1.17 | 0.028 | 1.80518 / 25.4 | element 7 |
| 14 | 13.96 | 0.1226 | 1.7737 / 49.2 | element 8 |
| 15 | -0.6989 | 0.0029 | air |  |
| 16 | 1.97 | 0.0827 | 1.8061 / 40.8 | element 9 |
| 17 | -3.278 | 1.1066 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 1.1066 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003748022_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 7: 1.7 here, 1.7 there.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 1.08442). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
