# Camera lens, 7 elements, 100 mm, f/1.2

- lens: US4099843A/embodiment-6
- source: US4099843A
- example: Embodiment 6 in text.md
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

A camera lens by Olympus Optical Co., Ltd. from the patent "Compact large-aperture photographic lens
system with long back focal length". It has 7 elements with spherical surfaces only. The focal
length is 100 mm at f/1.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 16.54 behind surface 6, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.171 | 10.22 | 1.83481 / 42.82 | element 1 |
| 2 | 379.002 | 0.19 | air |  |
| 3 | 54.883 | 10.78 | 1.834 / 37.19 | element 2 |
| 4 | 81.41 | 2.88 | air |  |
| 5 | 126.319 | 3.29 | 1.72825 / 28.46 | element 3 |
| 6 | 34.304 | 33.95 | air |  |
| 7 | -32.819 | 3.11 | 1.84666 / 23.9 | element 4 |
| 8 | -105.769 | 11.49 | 1.6779 / 55.33 | element 5 |
| 9 | -47.662 | 0.19 | air |  |
| 10 | -163.417 | 10.95 | 1.7725 / 49.6 | element 6 |
| 11 | -57.517 | 0.19 | air |  |
| 12 | 174.05 | 5.82 | 1.79952 / 42.24 | element 7 |
| 13 | -435.498 | 74.62 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 6 |
| bf | paraxial focus from the last surface of the table |  | 74.62 | mm | 0.298 | printed | the lens table of Embodiment 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004099843_Example06P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 0.5 times as large as the lens in the patent.
- Field: the plots of the patent are labelled up to this angle.
