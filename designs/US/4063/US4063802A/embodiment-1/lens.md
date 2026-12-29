# Camera lens, 5 elements, 100 mm, f/2.04

- lens: US4063802A/embodiment-1
- source: US4063802A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.04
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Telephotographic lens system having
short total length". It has 5 elements with spherical surfaces only. The focal length is 100 mm at
f/2.04.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 10 behind surface 6, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.514 | 7.34 | 1.72 / 50.25 | element 1 |
| 2 | 387.226 | 0.18 | air |  |
| 3 | 31.522 | 12.26 | 1.623 / 58.14 | element 2 |
| 4 | 64.95 | 4.1 | air |  |
| 5 | 145.777 | 1.65 | 1.7847 / 25.71 | element 3 |
| 6 | 21.474 | 20.05 | air |  |
| 7 | 174.254 | 8.94 | 1.7 / 48.08 | element 4 |
| 8 | -21.424 | 1.06 | 1.583 / 59.36 | element 5 |
| 9 | -163.873 | 51.807 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 51.807 | mm | 0.207 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004063802_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 7: 1.7 here, 1.7 there; thickness of
  surface 4: 4.1 here, 4.10587 there.
- The Zemax file is 0.85 times as large as the lens in the patent.
- Field: the plots of the patent are labelled up to this angle.
