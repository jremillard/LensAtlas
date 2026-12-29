# Camera lens, 6 elements, 100 mm, f/4

- lens: US4550987A/example-1
- source: US4550987A
- example: Example 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Optical Co., Ltd. from the patent "Small size telephoto lens". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.092 behind surface 8, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.906 | 3.16 | 1.51633 / 64.1 | element 1 |
| 2 | 743.002 | 1.01 | air |  |
| 3 | -195.959 | 1.13 | 1.76182 / 26.6 | element 2 |
| 4 | 115.403 | 0.05 | air |  |
| 5 | 28.295 | 2.91 | 1.51633 / 64.1 | element 3 |
| 6 | 77.569 | 23.12 | air |  |
| 7 | 33.415 | 1.46 | 1.51633 / 64.1 | element 4 |
| 8 | 70.853 | 10.64 | air |  |
| 9 | -17.946 | 0.92 | 1.744 / 44.7 | element 5 |
| 10 | 29.599 | 1.51 | air |  |
| 11 | 35.016 | 1.82 | 1.64769 / 33.8 | element 6 |
| 12 | -35.016 | 32.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 32.5 | mm | 0.13 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004550987_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 1.95 times as large as the lens in the patent.
- Field: the plots of the patent are labelled up to this angle.
