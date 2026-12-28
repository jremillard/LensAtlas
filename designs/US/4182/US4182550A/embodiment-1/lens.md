# Camera lens, 7 elements, 100 mm, f/1.2

- lens: US4182550A/embodiment-1
- source: US4182550A
- example: Embodiment 1 in text.md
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

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Modified gauss type lens system".
It has 7 elements with spherical surfaces only. The focal length is 100 mm at f/1.2, with a half
field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 16 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.05 | 11 | 1.7885 / 45.7 | element 1 |
| 2 | 404.87 | 0.44 | air |  |
| 3 | 51.06 | 10 | 1.7856 / 42.8 | element 2 |
| 4 | 80.1 | 3.7 | air |  |
| 5 | 99.43 | 3.6 | 1.7174 / 29.4 | element 3 |
| 6 | 33.09 | 32.13 | air |  |
| 7 | -35.98 | 3.5 | 1.7618 / 26.6 | element 4 |
| 8 | 519.44 | 16.7 | 1.7885 / 45.7 | element 5 |
| 9 | -59.97 | 0.3 | air |  |
| 10 | -335.5 | 10.4 | 1.7885 / 45.7 | element 6 |
| 11 | -71.84 | 0.31 | air |  |
| 12 | 208.23 | 5.5 | 1.7495 / 50.1 | element 7 |
| 13 | -513.55 | 71.9 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 71.9 | mm | 0.288 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04182550-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
