# Zoom lens, 10 elements, 29 mm, f/4

- lens: US5786942A/embodiment-1
- source: US5786942A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29
- f_number: 4
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens and aspherical lens".
It has 10 elements and one aspheric surface. The focal length is 29 mm at f/4, with a half field of
38.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -900 | 1.7 | 1.60311 / 60.7 | element 1 |
| 2 | 20.698 | 0.5 | 1.5254 | element 2 |
| 3 | 17.567 | 5.4 | air | asphere |
| 4 | 28.98 | 3.68 | 1.84666 / 23.8 | element 3 |
| 5 | 41.2 | 32.7 | air |  |
| 6 | 105.52 | 2.92 | 1.72916 / 54.7 | element 4 |
| 7 | -58.575 | 0.1 | air |  |
| 8 | 19.783 | 5.08 | 1.48749 / 70.2 | element 5 |
| 9 | -128.547 | 1.3 | 1.81786 / 23.7 | element 6 |
| 10 | 64 | 1.92 | air |  |
| 11 | infinity | 1.13 | air | stop |
| 12 | -263.618 | 1.58 | 1.80518 / 25.4 | element 7 |
| 13 | -64.516 | 1.3 | 1.6968 / 55.5 | element 8 |
| 14 | 52.387 | 15.39 | air |  |
| 15 | -993.485 | 3.78 | 1.72916 / 54.7 | element 9 |
| 16 | -25.674 | 1.43 | air |  |
| 17 | -16.202 | 1.3 | 1.80518 / 25.4 | element 10 |
| 18 | -21.88 | 36.69 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 6.66032E-06 | 2.80034E-09 | 1.09723E-11 | -2.43096E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29 | mm | 0.116 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 36.69 | mm | 0.147 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005786942_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
- The patent also prints the spaces of the other zoom positions: d5 = 32.7, 8.1, 2; d11 = 1.13,
  9.32, 14.19; d14 = 15.39, 7.19, 2.32.
