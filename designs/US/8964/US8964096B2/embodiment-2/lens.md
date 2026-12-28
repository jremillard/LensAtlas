# Camera lens, 8 elements, 51.5 mm

- lens: US8964096B2/embodiment-2
- source: US8964096B2
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.5
- f_number: not given
- half_field_deg: 23.32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging device". It has 8
elements and 2 aspheric surfaces. The focal length is 51.5 mm, with a half field of 23.32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7, as in the Zemax file.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 23.32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.429 | 5.744 | 1.834807 / 42.7 | element 1 |
| 2 | 582.707 | 0.1 | air |  |
| 3 | 24.497 | 4.861 | 1.904599 / 35.4 | element 2 |
| 4 | 42.17 | 1.5 | air | asphere |
| 5 | 78.28 | 1.6 | 1.761818 / 37.2 | element 3 |
| 6 | 17.331 | 9.946 | air |  |
| 7 | infinity | 7.607 | air | stop |
| 8 | -21.793 | 1.8 | 1.84666 / 23.7 | element 4 |
| 9 | 125.879 | 5.803 | 1.83481 / 42.7 | element 5 |
| 10 | -35.453 | 0.2 | air |  |
| 11 | 757.383 | 4.5 | 1.910822 / 35.2 | element 6 |
| 12 | -87.538 | 0.5 | air | asphere |
| 13 | -205.395 | 5.445 | 1.910822 / 35.2 | element 7 |
| 14 | -30.329 | 1 | 1.761818 / 26.6 | element 8 |
| 15 | -41.912 | 37.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.01E-06 | -9.23E-10 | -4.3E-12 | 1.53E-14 |
| 12 | 0 | 2.53E-06 | -9.11E-10 | 1.21E-11 | -3.07E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.5 | mm | 0.206 | printed | the lens table of Embodiment 2 |
| bf | paraxial focus from the last surface of the table |  | 37.7 | mm | 0.151 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08964096-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
