# Fisheye lens, 7 elements, 10.33 mm, f/3.64

- lens: US20130235467A1/embodiment-1
- source: US20130235467A1
- example: Embodiment 1 in text.md
- type: fisheye lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.33
- f_number: 3.64
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens by SAMSUNG ELECTRONICS CO., LTD. from the patent "FISH EYE LENS SYSTEM AND
PHOTOGRAPHING APPARATUS INCLUDING THE SAME". It has 7 elements and one aspheric surface. The focal
length is 10.33 mm at f/3.64, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.231 | 1 | 1.618 / 63.4 | element 1 |
| 2 | 8 | 4.6 | air |  |
| 3 | 15.601 | 0.6 | 1.72916 / 54.7 | element 2 |
| 4 | 5.896 | 2.07 | air |  |
| 5 | 11.044 | 3.36 | 1.6727 / 32.2 | element 3 |
| 6 | -6.559 | 0.7 | 1.8045 / 39.6 | element 4 |
| 7 | 37.781 | 2 | air |  |
| 8 | infinity | 2 | air | stop |
| 9 | 54.473 | 3.5 | 1.58913 / 61.1 | element 5 |
| 10 | -8.703 | 1.21 | air | asphere |
| 11 | -107.312 | 3.5 | 1.59349 / 67 | element 6 |
| 12 | -7.6 | 1.4 | 1.84666 / 23.8 | element 7 |
| 13 | -15.743 | 21.76 | air |  |
| 14 | infinity | 2 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | 0 | 8.556577E-05 | 1.478136E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.33 | mm | 0.0413 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20130235467_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d2 = 4.6, 3.8; d4 = 2.07, 2.86.
