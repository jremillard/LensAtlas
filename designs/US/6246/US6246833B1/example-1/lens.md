# Camera lens, 12 elements, 98.811 mm, f/2.92

- lens: US6246833B1/example-1
- source: US6246833B1
- example: Example 1 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 98.811
- f_number: 2.92
- half_field_deg: 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens and photographing
apparatus having the same". It has 12 elements with spherical surfaces only. The focal length is
98.811 mm at f/2.92, with a half field of 12.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.31 | 7.72 | 1.60311 / 60.6 | element 1 |
| 2 | -142.343 | 0.15 | air |  |
| 3 | 46.979 | 8.6 | 1.48749 / 70.2 | element 2 |
| 4 | -70.36 | 1.85 | 1.834 / 37.2 | element 3 |
| 5 | 93.869 | 0.15 | air |  |
| 6 | 46.984 | 5.02 | 1.48749 / 70.2 | element 4 |
| 7 | 376.053 | 1.62 | air |  |
| 8 | 257.987 | 1.4 | 1.7495 / 35.3 | element 5 |
| 9 | 22.692 | 4.8 | air |  |
| 10 | -61.296 | 1.4 | 1.51742 / 52.4 | element 6 |
| 11 | 26.68 | 4.49 | 1.84666 / 23.8 | element 7 |
| 12 | 425.16 | 18.82 | air |  |
| 13 | infinity | 3 | air | stop |
| 14 | infinity | 18.09 | air |  |
| 15 | 202.342 | 4.14 | 1.6968 / 55.5 | element 8 |
| 16 | -50.157 | 2.71 | air |  |
| 17 | 77.498 | 7.71 | 1.7725 / 49.6 | element 9 |
| 18 | -28.063 | 1.6 | 1.80518 / 25.4 | element 10 |
| 19 | 418.31 | 5.55 | air |  |
| 20 | -74.49 | 8.28 | 1.84666 / 23.8 | element 11 |
| 21 | -21.527 | 1.6 | 1.834 / 37.2 | element 12 |
| 22 | 323.565 | 52.3112 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 98.81071 | mm | 0.395 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06246833-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d7 = 1.62, 18.34; d12 = 18.82, 2.11; d14 = 18.09, 1.46; d19 = 5.55, 26.92.
