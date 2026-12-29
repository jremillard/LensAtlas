# Camera lens, 6 elements, 1219.2 mm, f/4.5

- lens: US2892381A/example-1
- source: US2892381A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1219.2
- f_number: 4.5
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Corrected photographic objective for night photography". It has 6
elements with spherical surfaces only. The focal length is 1219.2 mm at f/4.5, with a half field of
15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 6.774 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 441.579 | 42.6466 | 1.61272 / 58.6 | element 1 |
| 2 | 1027.227 | 3.7592 | air |  |
| 3 | 298.1198 | 31.2928 | 1.60565 / 37.9 | element 2 |
| 4 | 147.2946 | 81.3816 | 1.62041 / 60.3 | element 3 |
| 5 | 214.7316 | 275.463 | air |  |
| 6 | -236.2454 | 75.1332 | 1.62041 / 60.3 | element 4 |
| 7 | -161.163 | 34.8234 | 1.60565 / 37.9 | element 5 |
| 8 | -351.2058 | 3.7592 | air |  |
| 9 | 10433.81 | 43.815 | 1.60565 / 37.9 | element 6 |
| 10 | -764.413 | 772.033 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1219.2 | mm | 4.88 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 772.033 | mm | 3.09 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02892381-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `f` (calculated 47.9448), `bf`
  (calculated 30.3515). A number in the table or the printed value may be misprinted, or it is
  rounded differently.
- Converted from inches.
