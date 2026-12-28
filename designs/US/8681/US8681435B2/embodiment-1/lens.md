# Camera lens, 12 elements, 58.7 mm, f/2.46

- lens: US8681435B2/embodiment-1
- source: US8681435B2
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 58.7
- f_number: 2.46
- half_field_deg: 13.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Macro lens system and pickup device
including the same". It has 12 elements with spherical surfaces only. The focal length is 58.7 mm at
f/2.46, with a half field of 13.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.54 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | 27.448 | 7 | 1.618 / 63.4 | element 2 |
| 3 | -80.567 | 0.1 | air |  |
| 4 | 30.472 | 3.88 | 1.883 / 40.8 | element 3 |
| 5 | 84.25 | 1.8922 | air |  |
| 6 | infinity | 1 | 1.6727 / 32.2 | element 4 |
| 7 | 23.281 | 3.191 | air |  |
| 8 | -98.577 | 1 | 1.713 / 53.9 | element 5 |
| 9 | 18.42 | 3.5 | 1.84666 / 23.8 | element 6 |
| 10 | 45.542 | 13.4085 | air |  |
| 11 | 40.097 | 3.03 | 1.84666 / 23.8 | element 7 |
| 12 | -506.86 | 2.5 | air |  |
| 13 | infinity | 16.3183 | air | stop |
| 14 | -35.5 | 1 | 1.84666 / 23.8 | element 8 |
| 15 | 42.123 | 5.49 | 1.497 / 81.6 | element 9 |
| 16 | -30.96 | 0.1 | air |  |
| 17 | 109.136 | 3.73 | 1.883 / 40.8 | element 10 |
| 18 | -57.241 | 0.1 | air |  |
| 19 | 47.933 | 3.33 | 1.883 / 40.8 | element 11 |
| 20 | 352.589 | 2.2302 | air |  |
| 21 | -102.127 | 1.1 | 1.62004 / 36.3 | element 12 |
| 22 | 40.255 | 34.9999 | air |  |
| 23 | infinity | 3.7 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.554 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 58.7 | mm | 0.235 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08681435-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d5 = 1.8922, 7.387, 14.5347; d10 = 13.4085, 7.9137, 0.7659; d13 = 16.3183, 9.3162,
  3; d20 = 2.2302, 9.2323, 15.5485; d22 = 34.9999, 34.9999, 34.9999.
