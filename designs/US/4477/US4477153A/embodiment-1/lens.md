# Zoom lens, 11 elements, 20.5 to 34.5 mm

- lens: US4477153A/embodiment-1
- source: US4477153A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.5 to 34.5
- f_number: 3.5
- half_field_deg: 46.5 to 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Ultrawide angle zoom objective". It has 11
elements and one aspheric surface. The focal length is 20.5 to 34.5 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.18 behind surface 10, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d22 |
|---|---|---|---|---|---|
| 1 | 20.5 | 3.5 | 46.5 | 25.31 | 36.4188 |
| 2 | 27 | 3.5 | 38.7 | 11.19 | 43.3142 |
| 3 | 34.5 | 3.5 | 32.1 | 1.51 | 51.2696 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.9 | 2.1 | 1.72342 / 38 | element 1, asphere |
| 2 | 20.24 | 8.89 | air |  |
| 3 | 128.58 | 3.78 | 1.59551 / 39.2 | element 2 |
| 4 | -109.49 | 1.94 | air |  |
| 5 | -81.11 | 1.94 | 1.7725 / 49.6 | element 3 |
| 6 | 33.06 | 5.9 | air |  |
| 7 | 41.42 | 3.55 | 1.80518 / 25.4 | element 4 |
| 8 | 234.15 | d8 | air |  |
| 9 | 44.81 | 5.85 | 1.7725 / 49.6 | element 5 |
| 10 | -398.69 | 2 | air |  |
| 11 | 56.82 | 5.85 | 1.8061 / 40.9 | element 6 |
| 12 | -63.65 | 2.88 | air |  |
| 13 | -27.4 | 3.06 | 1.84666 / 23.9 | element 7 |
| 14 | 559.54 | 3.26 | air |  |
| 15 | 415 | 2.36 | 1.618 / 63.4 | element 8 |
| 16 | -47.28 | 0.66 | air |  |
| 17 | -1900.55 | 1.6 | 1.834 / 37.2 | element 9 |
| 18 | 31.95 | 1.51 | air |  |
| 19 | -314.71 | 2.81 | 1.497 / 81.6 | element 10 |
| 20 | -26.03 | 0.1 | air |  |
| 21 | 187.39 | 2.85 | 1.48749 / 70.1 | element 11 |
| 22 | -47.9 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.52E-06 | -3.09E-09 | 4.57E-12 | -1.16E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.5 | mm | 0.082 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 27 | mm | 0.108 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 34.5 | mm | 0.138 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004477153_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to these angles.
- Aperture: the plots of the patent are labelled with this F-number.
