# Camera lens, 6 elements, 1 mm, f/2

- lens: US4277149A/embodiment-7
- source: US4277149A
- example: Embodiment 7 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 25.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Modified gauss type lens system".
It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/2, with a half field
of 25.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 0.09698 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.833 | 0.065 | 1.781 / 44.5 | element 1 |
| 2 | 7.3944 | 0.0025 | air |  |
| 3 | 0.4323 | 0.0745 | 1.7495 / 50.1 | element 2 |
| 4 | 0.6501 | 0.03 | air |  |
| 5 | 1.5467 | 0.026 | 1.7006 / 30.1 | element 3 |
| 6 | 0.3432 | 0.2032 | air |  |
| 7 | -0.2891 | 0.026 | 1.6398 / 35.3 | element 4 |
| 8 | -1.6219 | 0.085 | 1.7545 / 50.1 | element 5 |
| 9 | -0.3926 | 0.0025 | air |  |
| 10 | 13.83 | 0.066 | 1.6968 / 55.5 | element 6 |
| 11 | -0.728 | 0.8014 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 7 |
| bf | paraxial focus from the last surface of the table |  | 0.8014 | mm | 0.006 | printed | the lens table of Embodiment 7 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004277149_Example07P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 45 times as large as the lens in the patent.
