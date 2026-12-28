# Telephoto lens, 12 elements, 133.82 mm, f/2.9

- lens: US6384975B1/example-1
- source: US6384975B1
- example: Example 1 in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 133.82
- f_number: 2.9
- half_field_deg: 9.19
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Image stabilizing optical lens device
with decentering of lens sub-unit". It has 12 elements with spherical surfaces only. The focal
length is 133.82 mm at f/2.9, with a half field of 9.19 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.185 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.98 | 6 | 1.51633 / 64.2 | element 1 |
| 2 | 7666.28 | 0.2 | air |  |
| 3 | 68.62 | 5.5 | 1.51633 / 64.2 | element 2 |
| 4 | 606.3 | 0.2 | air |  |
| 5 | 61.94 | 8 | 1.51633 / 64.2 | element 3 |
| 6 | -420.18 | 2 | 1.80518 / 25.4 | element 4 |
| 7 | 81.18 | 20 | air |  |
| 8 | 307.55 | 3 | 1.80518 / 25.4 | element 5, stop |
| 9 | -114.08 | 1.5 | 1.7725 / 49.6 | element 6 |
| 10 | 49.9 | 13 | air |  |
| 11 | 272.59 | 3 | 1.76182 / 26.5 | element 7 |
| 12 | -40.5 | 1.3 | 1.51742 / 52.4 | element 8 |
| 13 | 64.23 | 1.5 | air |  |
| 14 | -119.76 | 1.3 | 1.7725 / 49.6 | element 9 |
| 15 | 46.25 | 4 | air |  |
| 16 | 99.04 | 3 | 1.7725 / 49.6 | element 10 |
| 17 | -126.36 | 0.2 | air |  |
| 18 | 59.37 | 5 | 1.7725 / 49.6 | element 11 |
| 19 | -42.57 | 1.3 | 1.80518 / 25.4 | element 12 |
| 20 | 736.42 | 50.68 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 133.82 | mm | 0.535 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 50.68 | mm | 0.203 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06384975-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
