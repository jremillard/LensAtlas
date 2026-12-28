# Camera lens, 13 elements, 60.72 mm, f/2.86

- lens: US10048474B2/example-1
- source: US10048474B2
- example: Example 1 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60.72
- f_number: 2.86
- half_field_deg: 10.39
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Lens system and image pickup device equipped
with the same". It has 13 elements with spherical surfaces only. The focal length is 60.72 mm at
f/2.86, with a half field of 10.39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 13. The lens table prints only the whole space. The Zemax file has the
  stop 3 behind surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.917 | 4.5 | 1.71819 / 48.99 | element 1 |
| 2 | -74.106 | 0.1 | air |  |
| 3 | 36.34 | 3.9 | 1.71717 / 55.11 | element 2 |
| 4 | 263.105 | 1.31 | air |  |
| 5 | -98.543 | 1.6 | 1.84666 / 23.78 | element 3 |
| 6 | 91.577 | 0.1 | air |  |
| 7 | 31.563 | 3.86 | 1.497 / 81.54 | element 4 |
| 8 | infinity | 2 | air |  |
| 9 | 145.625 | 1.2 | 1.83632 / 37.52 | element 5 |
| 10 | 19.317 | 2.72 | air |  |
| 11 | -58.516 | 1.2 | 1.7482 / 49.61 | element 6 |
| 12 | 19.221 | 3.59 | 1.84666 / 23.78 | element 7 |
| 13 | infinity | 28.16 | air |  |
| 14 | 74.677 | 3.01 | 1.69471 / 55.93 | element 8 |
| 15 | -35.826 | 0.1 | air |  |
| 16 | 40.656 | 4 | 1.71828 / 55.07 | element 9 |
| 17 | -28.582 | 1.2 | 1.84666 / 23.78 | element 10 |
| 18 | 222.947 | 4.65 | air |  |
| 19 | -341.916 | 1.2 | 1.55368 / 63.72 | element 11 |
| 20 | 43.767 | 6.43 | air |  |
| 21 | -27.685 | 1.2 | 1.70567 / 55.52 | element 12 |
| 22 | 50 | 3.15 | 1.76659 / 28.36 | element 13 |
| 23 | -47.066 | 19.4 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60.72 | mm | 0.243 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 19.4 | mm | 0.0776 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US010048474_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent has the stop between surfaces 13 and 14, 15.05 in front of surface 14.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d8 = 50.22, 37.54; d13 = 2.319, 1.041; d18 = 11.66, 5.74; d20 = 0.05, 0.082.
