# Camera lens, 11 elements, 100 mm, f/1.4

- lens: US4852984A/example-1
- source: US4852984A
- example: Example 1 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 13.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Telephoto lens of large aperture ratio". It
has 11 elements with spherical surfaces only. The focal length is 100 mm at f/1.4, with a half field
of 13.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.32 | 8.3 | 1.60311 / 60.7 | element 1 |
| 2 | -909.54 | 0.18 | air |  |
| 3 | 62.01 | 8.83 | 1.6968 / 55.5 | element 2 |
| 4 | 190.63 | 0.18 | air |  |
| 5 | 44.91 | 10.67 | 1.744 / 44.8 | element 3 |
| 6 | 99.45 | 1.19 | air |  |
| 7 | 125.98 | 1.78 | 1.80518 / 25.4 | element 4 |
| 8 | 32.33 | 9.72 | air |  |
| 9 | 1066.72 | 1.78 | 1.5725 / 57.8 | element 5 |
| 10 | 47.61 | 5.93 | air |  |
| 11 | -138.94 | 1.78 | 1.62606 / 39.2 | element 6, stop |
| 12 | 118.52 | 5.93 | 1.76182 / 26.6 | element 7 |
| 13 | -347.51 | 20.18 | air |  |
| 14 | -38.9 | 2.37 | 1.7552 / 27.5 | element 8 |
| 15 | -592.62 | 7.11 | 1.7725 / 49.6 | element 9 |
| 16 | -56.84 | 0.24 | air |  |
| 17 | -254.19 | 4.95 | 1.7859 / 44.2 | element 10 |
| 18 | -64.89 | 0.24 | air |  |
| 19 | 66.72 | 6.62 | 1.6968 / 55.5 | element 11 |
| 20 | 642.71 | 47.0002 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04852984-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
