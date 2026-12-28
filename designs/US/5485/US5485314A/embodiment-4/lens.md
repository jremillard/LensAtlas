# Zoom lens, 7 elements, 28.8 to 77.6 mm

- lens: US5485314A/embodiment-4
- source: US5485314A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 77.6
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Standard zoom lens". It has 7 elements and one
aspheric surface. The focal length is 28.8 to 77.6 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 0.73 behind surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 |
|---|---|---|---|---|---|
| 1 | 28.8 | not given | not given | 39.2856 | 42.8187 |
| 2 | 50 | not given | not given | 13.4711 | 58.9639 |
| 3 | 77.6 | not given | not given | 0.9985 | 79.9811 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.086 | 2.2 | 1.77279 | element 1 |
| 2 | 19.5 | 0.03 | 1.49712 | element 2 |
| 3 | 16.891 | 7.81 | air | asphere |
| 4 | 26.633 | 3.8 | 1.80458 | element 3 |
| 5 | 42.414 | d5 | air |  |
| 6 | 25.554 | 4.1 | 1.64 | element 4 |
| 7 | -186.207 | 1.4 | air |  |
| 8 | 22.446 | 3.45 | 1.5168 | element 5 |
| 9 | 267.68 | 0.7 | air |  |
| 10 | -61.313 | 6.85 | 1.79504 / 11 | element 6 |
| 11 | 18.917 | 1.35 | air |  |
| 12 | 141.576 | 2.45 | 1.64831 / 13 | element 7 |
| 13 | -29.366 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.3431 | -4.309E-06 | -1.4986E-08 | 2.6086E-11 | -2.6365E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | the lens table of Embodiment 4 |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | the lens table of Embodiment 4 |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | the lens table of Embodiment 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005485314_Example04_Tale63.zmx` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
