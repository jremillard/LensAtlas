# Camera lens, 7 elements, 1 mm

- lens: US4094588A/embodiment-1
- source: US4094588A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.4
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large-aperture photographic lens
system". It has 7 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.1845 behind surface 6, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6147 | 0.1158 | 1.6204 / 60.3 | element 1 |
| 2 | 2.9052 | 0.0019 | air |  |
| 3 | 0.4738 | 0.0777 | 1.6935 / 50.8 | element 2 |
| 4 | 0.8002 | 0.0468 | air |  |
| 5 | 1.0617 | 0.0203 | 1.5814 / 40.8 | element 3 |
| 6 | 0.2764 | 0.3357 | air |  |
| 7 | -0.2984 | 0.0193 | 1.7552 / 27.5 | element 4 |
| 8 | 15.8469 | 0.116 | 1.6935 / 53.3 | element 5 |
| 9 | -0.5113 | 0.0019 | air |  |
| 10 | -1.0617 | 0.089 | 1.8061 / 40.9 | element 6 |
| 11 | -0.4676 | 0.0023 | air |  |
| 12 | 1.8784 | 0.057 | 1.6935 / 50.8 | element 7 |
| 13 | -2.2973 | 0.743 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.743 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004094588_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 50 times as large as the lens in the patent.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
