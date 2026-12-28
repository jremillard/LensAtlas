# Camera lens, 9 elements, 148.5 mm, f/2.8

- lens: US6317275B1/embodiment-1
- source: US6317275B1
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 148.5
- f_number: 2.8
- half_field_deg: 13.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Internal focusing telephoto
lens". It has 9 elements with spherical surfaces only. The focal length is 148.5 mm at f/2.8, with a
half field of 13.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 10. The lens table prints only the whole space. The Zemax file has the
  stop 15 behind surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.539 | 6.09 | 1.60311 / 60.7 | element 1 |
| 2 | 1176.186 | 0.2 | air |  |
| 3 | 51.302 | 6.43 | 1.618 / 63.4 | element 2 |
| 4 | 98.325 | 0.2 | air |  |
| 5 | 40.185 | 8.1 | 1.618 / 63.4 | element 3 |
| 6 | 115.81 | 3.45 | 1.6398 / 34.5 | element 4 |
| 7 | 28.271 | 9.07 | air |  |
| 8 | 436.421 | 3.13 | 1.80518 / 25.4 | element 5 |
| 9 | -296.144 | 3 | 1.65844 / 50.9 | element 6 |
| 10 | 62.204 | 23.24 | air |  |
| 11 | -56.679 | 3 | 1.57501 / 41.5 | element 7 |
| 12 | 45.758 | 7.49 | 1.56883 / 56.3 | element 8 |
| 13 | -62.358 | 10.2 | air |  |
| 14 | 104.769 | 4.58 | 1.72 / 42 | element 9 |
| 15 | -1878.877 | 75.54 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 148.5 | mm | 0.594 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 75.54 | mm | 0.302 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06317275-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d7 = 9.07, 11.91, 24.44; d10 = 23.24, 20.41, 7.87.
