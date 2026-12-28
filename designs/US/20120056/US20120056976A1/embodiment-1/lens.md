# Camera lens, 6 elements, 20.263 mm, f/2.86

- lens: US20120056976A1/embodiment-1
- source: US20120056976A1
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.263
- f_number: 2.86
- half_field_deg: 37.54
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "WIDE ANGLE LENS SYSTEM AND
PHOTOGRAPHING APPARATUS". It has 6 elements and one aspheric surface. The focal length is 20.263 mm
at f/2.86, with a half field of 37.54 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5393 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.28 | 1.3 | 1.7433 / 49.2 | element 1 |
| 2 | 7.819 | 3.82 | air |  |
| 3 | -22.5 | 0.8 | 1.51823 / 59 | element 2 |
| 4 | 16.2 | 2.67 | 1.883 / 40.8 | element 3 |
| 5 | -49.03 | 2.39 | air |  |
| 6 | infinity | 4.05 | air | stop |
| 7 | 24.1 | 4.4 | 1.8042 / 46.5 | element 4 |
| 8 | -9.6 | 1 | 1.69895 / 30.1 | element 5 |
| 9 | 25.17 | 1.74 | air |  |
| 10 | -105 | 2.74 | 1.68997 / 53 | element 6 |
| 11 | -16.4 | 22.539 | air | asphere |
| 12 | infinity | 1.12 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.46 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -1 | 3.28982E-05 | 9.45759E-08 | 5.80525E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.2634 | mm | 0.0811 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.46 | mm | 0.0101 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20120056976_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 0.488235). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d11 = 22.539, 22.876, 26.186.
