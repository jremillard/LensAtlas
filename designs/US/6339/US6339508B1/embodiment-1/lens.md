# Camera lens, 5 elements, 9.88 mm, f/2.8

- lens: US6339508B1/embodiment-1
- source: US6339508B1
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.88
- f_number: 2.8
- half_field_deg: 29.56
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic optical system". It has 5
elements and 2 aspheric surfaces. The focal length is 9.88 mm at f/2.8, with a half field of 29.56
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.56 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.746 | 1.8 | 1.48749 / 70.23 | element 1 |
| 2 | 9.841 | 21.36 | air |  |
| 3 | infinity | 5.09 | air | stop |
| 4 | 96.67 | 4.16 | 1.6935 / 53.2 | element 2 |
| 5 | -14.943 | 0.08 | air | asphere |
| 6 | 9.051 | 6.95 | 1.62041 / 60.29 | element 3 |
| 7 | -33.014 | 0.98 | 1.80518 / 25.42 | element 4 |
| 8 | 5.859 | 4.21 | air |  |
| 9 | -51.618 | 5.06 | 1.58913 / 61.28 | element 5 |
| 10 | -7.361 | 1.5 | air | asphere |
| 11 | infinity | 1 | 1.51633 / 64.14 |  |
| 12 | infinity | 1.6 | 1.54771 / 62.84 |  |
| 13 | infinity | 2.4267 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 6.18542E-05 | 3.07784E-07 | 0 |
| 10 | 0 | 4.92151E-04 | -3.57904E-06 | 4.22919E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.88 | mm | 0.0395 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06339508-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
