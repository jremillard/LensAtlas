# Telephoto lens, 7 elements, 135 mm, f/3.4

- lens: US4826301A/example-4
- source: US4826301A
- example: Example 4 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135
- f_number: 3.4
- half_field_deg: 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Photographic system having soft focus
function". It has 7 elements and one aspheric surface. The focal length is 135 mm at f/3.4, with a
half field of 9.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.67 | 9 | 1.62299 / 58.2 | element 1 |
| 2 | -2495.01 | 0.15 | air |  |
| 3 | 92.46 | 5.5 | 1.62299 / 60.7 | element 2 |
| 4 | -376.32 | 1.71 | air |  |
| 5 | -195.53 | 2.2 | 1.80518 / 25.4 | element 3 |
| 6 | 133.01 | 0.8 | air |  |
| 7 | 30.44 | 2.6 | 1.58313 / 59.4 | element 4, asphere |
| 8 | 26.23 | 17.57 | air |  |
| 9 | infinity | 6 | air | stop |
| 10 | -93.04 | 2.7 | 1.7552 / 27.5 | element 5 |
| 11 | -42.03 | 1.39 | 1.54072 / 47.2 | element 6 |
| 12 | 38.39 | 19.8 | air |  |
| 13 | 92.51 | 5.3 | 1.48749 / 70.2 | element 7 |
| 14 | -68.92 | 59.577 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -5.88E-07 | -1.588E-10 | -2.038E-12 | 2.54E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135 | mm | 0.54 | printed | the lens table of Example 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004826301_Example04P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
