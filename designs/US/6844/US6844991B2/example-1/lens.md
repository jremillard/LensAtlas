# Fisheye lens, 8 elements, 10 mm, f/2.8

- lens: US6844991B2/example-1
- source: US6844991B2
- example: Example 1 in text.md
- type: fisheye lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.8
- half_field_deg: 90.15
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens by Nikon Corporation from the patent "Fisheye lens". It has 8 elements with spherical
surfaces only. The focal length is 10 mm at f/2.8, with a half field of 90.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70 | 1.5 | 1.60311 / 60.68 | element 1 |
| 2 | 14.9 | 13.6 | air |  |
| 3 | 36.5 | 1 | 1.7725 / 49.61 | element 2 |
| 4 | 15.3 | 16.9 | air |  |
| 5 | -956.3 | 1 | 1.755 / 52.32 | element 3 |
| 6 | 10.25 | 3.6 | 1.68893 / 31.07 | element 4 |
| 7 | -66.6 | 0.85 | air |  |
| 8 | infinity | 8.2 | air | stop |
| 9 | infinity | 1 | 1.51633 / 64.14 |  |
| 10 | infinity | 3.98 | air |  |
| 11 | 78.5 | 2.43 | 1.456 / 90.3 | element 5 |
| 12 | -32.6 | 1 | air |  |
| 13 | -232.9 | 1 | 1.84666 / 23.78 | element 6 |
| 14 | 27.2 | 4 | 1.48749 / 70.24 | element 7 |
| 15 | -29.9 | 0.1 | air |  |
| 16 | 41.2 | 3.78 | 1.48749 / 70.24 | element 8 |
| 17 | -45.873 | 38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 38 | mm | 0.152 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06844991-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
