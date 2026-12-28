# Camera lens, 10 elements, 59.98 mm, f/2.9

- lens: US9001440B2/embodiment-1
- source: US9001440B2
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 59.98
- f_number: 2.9
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Macro lens system". It has 10
elements and 2 aspheric surfaces. The focal length is 59.98 mm at f/2.9, with a half field of 20
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 307.298 | 1.3 | 1.6393 / 44.9 | element 1 |
| 2 | 26.439 | 2.7 | air |  |
| 3 | 26.256 | 5.71 | 1.788 / 47.5 | element 2 |
| 4 | -122.512 | 0.2 | air |  |
| 5 | 27.689 | 3.9 | 1.8042 / 46.5 | element 3 |
| 6 | 61.838 | 0.89 | air |  |
| 7 | 3339.978 | 1.2 | 1.53172 / 48.8 | element 4 |
| 8 | 20.767 | 5.79 | air |  |
| 9 | -27.912 | 1.2 | 1.60342 / 38 | element 5 |
| 10 | 25.103 | 3.83 | 1.497 / 81.6 | element 6 |
| 11 | -287.27 | 0.2 | air |  |
| 12 | 43.279 | 3.33 | 1.61881 / 63.8 | element 7 |
| 13 | -33.323 | 1 | air | asphere |
| 14 | infinity | 2 | air | stop |
| 15 | -179.73 | 1.2 | 1.61881 / 63.8 | element 8, asphere |
| 16 | 39.888 | 11.21 | air |  |
| 17 | 97.181 | 5.06 | 1.8042 / 46.5 | element 9 |
| 18 | -46.032 | 1.1 | air |  |
| 19 | -38.096 | 1.2 | 1.69895 / 30 | element 10 |
| 20 | -77.091 | 37.11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 13 | 0 | 1.153E-05 | 1.789E-08 |
| 15 | 0 | 2.341E-06 | -1.22E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59.98 | mm | 0.24 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 37.11 | mm | 0.148 | printed | the lens table of Embodiment 1 |
| ih | image height of the chief ray, magnitude | 20.0 deg | 21.64 | mm | 0.433 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US09001440-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
- The patent also prints the spaces for close focus. Only infinity, the first column, is used here:
  d14 = 2, 13.276.
