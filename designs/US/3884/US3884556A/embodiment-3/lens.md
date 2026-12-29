# Camera lens, 7 elements, 1 mm, f/3.5

- lens: US3884556A/embodiment-3
- source: US3884556A
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 46
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Retrofocus wide-angle lens system". It
has 7 elements with spherical surfaces only. The focal length is 1 mm at f/3.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.01057 behind surface 8, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6253 | 0.1858 | 1.72 / 42.1 | element 1 |
| 2 | 3.2365 | 0.0046 | air |  |
| 3 | 0.9343 | 0.0697 | 1.618 / 63.4 | element 2 |
| 4 | 0.4107 | 0.1802 | air |  |
| 5 | 1.025 | 0.0697 | 1.713 / 54 | element 3 |
| 6 | 0.4124 | 0.1263 | air |  |
| 7 | 1.1107 | 0.6153 | 1.5955 / 39.2 | element 4 |
| 8 | -0.7086 | 0.0743 | air |  |
| 9 | -1.1192 | 0.2164 | 1.8467 / 23.9 | element 5 |
| 10 | 3.8385 | 0.0302 | air |  |
| 11 | -2.0152 | 0.0929 | 1.618 / 63.4 | element 6 |
| 12 | -0.6649 | 0.007 | air |  |
| 13 | -11.869 | 0.1254 | 1.618 / 63.4 | element 7 |
| 14 | -0.9824 | 1.7335 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 3 |
| bf | paraxial focus from the last surface of the table |  | 1.7335 | mm | 0.00693 | printed | the lens table of Embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003884556_Example03P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 21 times as large as the lens in the patent.
- Field: the plots of the patent are labelled up to this angle.
