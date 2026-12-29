# Camera lens, 8 elements, 60 mm, f/2.82

- lens: US5751485A/embodiment-1
- source: US5751485A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60
- f_number: 2.82
- half_field_deg: 19.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Lens capable of short distance photographing
with vibration reduction function". It has 8 elements with spherical surfaces only. The focal length
is 60 mm at f/2.82, with a half field of 19.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.76963 behind surface 6, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.8774 | 2.8 | 1.76684 / 46.79 | element 1 |
| 2 | -205.2345 | 0.1 | air |  |
| 3 | 17.8517 | 3.5 | 1.717 / 48.06 | element 2 |
| 4 | 35.801 | 1 | air |  |
| 5 | 93.5847 | 1.2 | 1.62588 / 35.7 | element 3 |
| 6 | 15.502 | 6.04963 | air |  |
| 7 | -23.4716 | 1.2 | 1.69895 / 30.05 | element 4 |
| 8 | 120.028 | 9 | 1.713 / 53.89 | element 5 |
| 9 | -28.6509 | 0.2 | air |  |
| 10 | 312.7704 | 2.8 | 1.76684 / 46.79 | element 6 |
| 11 | -60.9477 | 1.23344 | air |  |
| 12 | 280.3072 | 4.2 | 1.64831 / 33.75 | element 7 |
| 13 | -38.6396 | 1.5 | air |  |
| 14 | -36.7728 | 1.5 | 1.79631 / 40.9 | element 8 |
| 15 | 192.9172 | 39.38439 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59.9998 | mm | 0.24 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 39.38439 | mm | 0.158 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005751485_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d6 = 6.04963, 10.97933, 15.9179; d11 = 1.23344, 21.7738, 44.1392.
- The Zemax file has the stop at this distance for an object at infinity. It lies elsewhere in the
  close-focus position.
