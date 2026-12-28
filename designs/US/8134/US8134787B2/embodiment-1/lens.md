# Fisheye lens, 5 elements, 0.834 mm

- lens: US8134787B2/embodiment-1
- source: US8134787B2
- example: Embodiment 1 in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.834
- f_number: not given
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens by Nidec Nissin Corporation from the patent "Super-wide angle lens". It has 5
elements and 7 aspheric surfaces. The focal length is 0.834 mm, with a half field of 95 degrees.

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
- Half field: 95.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.374 | 0.8 | 1.5168 / 64.2 | element 1 |
| 2 | 2.563 | 2.426 | air |  |
| 3 | -17.403 | 0.8 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 1.203 | 1.285 | air | asphere |
| 5 | 4.429 | 1.5 | 1.58547 / 29.9 | element 3, asphere |
| 6 | -3.935 | 0.555 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 1.841 | 0.7 | 1.58547 / 29.9 | element 4, asphere |
| 9 | 0.451 | 1.902 | 1.52996 / 55.8 | element 5, asphere |
| 10 | -1.661 | 0.7 | air | asphere |
| 11 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.566 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -233.398 | -7.6E-04 | -1.3E-04 | 9.51E-06 |
| 4 | -0.71717 | -5.82E-03 | 1.8467E-02 | -2.79E-03 |
| 5 | -0.41233 | 8.581E-03 | 1.5174E-02 | -3.75E-03 |
| 6 | 0 | 1.9723E-02 | -5.46E-03 | 0 |
| 8 | -1.92713 | -1.156E-02 | 2.4463E-02 | 0 |
| 9 | -1.10009 | -1.707E-01 | 1.312E-01 | -2.413E-02 |
| 10 | -5.37519 | -4.309E-02 | 3.4263E-02 | 1.9061E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.834 | mm | 0.006 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.566 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08134787-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
