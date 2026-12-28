# Camera lens, 6 elements, 48 mm, f/4.5

- lens: US2892381A/example-1
- source: US2892381A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48
- f_number: 4.5
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Corrected photographic objective for night photography". It has 6
elements with spherical surfaces only. The focal length is 48 mm at f/4.5, with a half field of 15
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 6.774 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.385 | 1.679 | 1.61272 / 58.6 | element 1 |
| 2 | 40.442 | 0.148 | air |  |
| 3 | 11.737 | 1.232 | 1.60565 / 37.9 | element 2 |
| 4 | 5.799 | 3.204 | 1.62041 / 60.3 | element 3 |
| 5 | 8.454 | 10.845 | air |  |
| 6 | -9.301 | 2.958 | 1.62041 / 60.3 | element 4 |
| 7 | -6.345 | 1.371 | 1.60565 / 37.9 | element 5 |
| 8 | -13.827 | 0.148 | air |  |
| 9 | 410.78 | 1.725 | 1.60565 / 37.9 | element 6 |
| 10 | -30.095 | 30.395 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48 | mm | 0.192 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 30.395 | mm | 0.122 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02892381-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
