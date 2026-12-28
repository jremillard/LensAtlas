# Telephoto lens, 9 elements, 195 mm, f/2.8

- lens: US5325234A/example-1
- source: US5325234A
- example: Example 1 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 195
- f_number: 2.8
- half_field_deg: 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It
has 9 elements with spherical surfaces only. The focal length is 195 mm at f/2.8, with a half field
of 6.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.283 | 7.51 | 1.48749 / 70.2 | element 1 |
| 2 | 1503.159 | 0.2 | air |  |
| 3 | 54.297 | 11.71 | 1.497 / 81.6 | element 2 |
| 4 | 230.272 | 2.24 | air |  |
| 5 | 44.263 | 8.97 | 1.497 / 81.6 | element 3 |
| 6 | 99.345 | 1.48 | air |  |
| 7 | 168.332 | 2.5 | 1.60342 / 38 | element 4 |
| 8 | 31.986 | 22.81 | air |  |
| 9 | 84.712 | 3.96 | 1.48749 / 70.2 | element 5 |
| 10 | 272.962 | 4.55 | air |  |
| 11 | infinity | 0 | air | stop |
| 12 | 1135.179 | 5.16 | 1.7495 / 35.3 | element 6 |
| 13 | -40.47 | 2 | 1.7 / 48.1 | element 7 |
| 14 | 40.47 | 26.32 | air |  |
| 15 | -46.838 | 2 | 1.78472 / 25.7 | element 8 |
| 16 | -63.487 | 3.18 | air |  |
| 17 | 91.139 | 4.4 | 1.54814 / 45.8 | element 9 |
| 18 | -91.139 | 67.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 195 | mm | 0.78 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 67.5 | mm | 0.27 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05325234-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d10 = 4.55, 17.23; d14 = 26.32, 13.64.
