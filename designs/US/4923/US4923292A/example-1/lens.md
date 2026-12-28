# Camera lens, 8 elements, 49.97 mm, f/2.8

- lens: US4923292A/example-1
- source: US4923292A
- example: Example 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49.97
- f_number: 2.8
- half_field_deg: 23.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Macro lens system". It has 8
elements with spherical surfaces only. The focal length is 49.97 mm at f/2.8, with a half field of
23.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 8.462 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.495 | 1.65 | 1.51633 / 64.1 | element 1 |
| 2 | 24.144 | 14.08 | air |  |
| 3 | 22.308 | 4.16 | 1.58313 / 59.4 | element 2 |
| 4 | 2539.384 | 0.1 | air |  |
| 5 | 14.753 | 3.06 | 1.69895 / 30.1 | element 3 |
| 6 | 12.304 | 14.55 | air |  |
| 7 | -15.364 | 1.3 | 1.80518 / 25.4 | element 4 |
| 8 | 308.065 | 0.52 | air |  |
| 9 | -121.136 | 4.28 | 1.72 / 46 | element 5 |
| 10 | -19.091 | 0.46 | air |  |
| 11 | 57.74 | 3.42 | 1.8061 / 40.9 | element 6 |
| 12 | -69.466 | 1 | air |  |
| 13 | 121.956 | 1.3 | 1.7495 / 35.3 | element 7 |
| 14 | 40.95 | 5.69 | air |  |
| 15 | 220.799 | 2.64 | 1.74077 / 27.8 | element 8 |
| 16 | -121.188 | 37.9016 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.97 | mm | 0.2 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04923292-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
