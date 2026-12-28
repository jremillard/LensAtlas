# Camera lens, 7 elements, 100 mm, f/1.2

- lens: US3738736A/example-3
- source: US3738736A
- example: Example 3 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.2
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "PHOTOGRAPHIC LENS SYSTEM OF GREAT RELATIVE
APERTURE". It has 7 elements with spherical surfaces only. The focal length is 100 mm at f/1.2, with
a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 18.02 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.969 | 10.85 | 1.79631 / 40.8 | element 1 |
| 2 | 968.992 | 0.19 | air |  |
| 3 | 56.202 | 15.5 | 1.76684 / 46.6 | element 2 |
| 4 | 115.31 | 2.91 | air |  |
| 5 | 155.039 | 2.91 | 1.68893 / 31.1 | element 3 |
| 6 | 35.754 | 34.5 | air |  |
| 7 | -35.601 | 2.13 | 1.7552 / 27.5 | element 4 |
| 8 | infinity | 16.67 | 1.77279 / 49.5 | element 5 |
| 9 | -57.171 | 0.19 | air |  |
| 10 | -237.5 | 11.82 | 1.713 / 53.9 | element 6 |
| 11 | -67.054 | 0.19 | air |  |
| 12 | 176.357 | 6.4 | 1.76684 / 46.6 | element 7 |
| 13 | -416.759 | 74.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 3 |
| bf | paraxial focus from the last surface of the table |  | 74.2 | mm | 0.297 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003738736_Example03P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 0.516 times as large as the lens in the patent.
