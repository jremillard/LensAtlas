# Telephoto lens, 12 elements, 131.5 mm, f/3.6

- lens: US4192577A/embodiment-1
- source: US4192577A
- example: Embodiment 1 in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 131.5
- f_number: 3.6
- half_field_deg: 9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 131.5 mm at f/3.6, with a half field of 9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 13. The lens table prints only the whole space. The Zemax file has the
  stop 1.75 behind surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.86 | 1.7 | 1.8052 / 25.4 | element 1 |
| 2 | 46.23 | 5.9 | 1.67 / 57.1 | element 2 |
| 3 | 148.12 | 0.1 | air |  |
| 4 | 70.02 | 4.6 | 1.6783 / 49 | element 3 |
| 5 | 580 | 34.69 | air |  |
| 6 | -683.8 | 1.3 | 1.6968 / 55.5 | element 4 |
| 7 | 22.73 | 4.6 | air |  |
| 8 | -268.06 | 1.2 | 1.6583 / 58.5 | element 5 |
| 9 | 72.97 | 0.5 | air |  |
| 10 | 33.01 | 3 | 1.8052 / 25.4 | element 6 |
| 11 | 103 | 3.67 | air |  |
| 12 | -43.55 | 1.2 | 1.67 / 57.1 | element 7 |
| 13 | -104.04 | 2.5 | air |  |
| 14 | 90.98 | 4.5 | 1.6214 / 61.3 | element 8 |
| 15 | -54.03 | 0.1 | air |  |
| 16 | 36.97 | 6.5 | 1.5168 / 64 | element 9 |
| 17 | -45.15 | 2 | 1.8074 / 31.6 | element 10 |
| 18 | 375.3 | 27.5 | air |  |
| 19 | 295.8 | 4 | 1.6214 / 61.3 | element 11 |
| 20 | -48.74 | 7.05 | air |  |
| 21 | -24.41 | 2 | 1.67 / 47.2 | element 12 |
| 22 | -56.36 | 44.552 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 131.5 | mm | 0.526 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004192577_Example01P.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
