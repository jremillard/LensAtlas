# Camera lens, 6 elements, 35 mm, f/2.1

- lens: US6384987B1/embodiment-5
- source: US6384987B1
- example: Embodiment 5 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 2.1
- half_field_deg: 32.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle lens system". It
has 6 elements and one aspheric surface. The focal length is 35 mm at f/2.1, with a half field of
32.2 degrees.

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
- Half field: 32.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.164 | 1.5 | 1.52249 / 59.8 | element 1 |
| 2 | 18.754 | 15.084 | air |  |
| 3 | 28.785 | 8.5 | 1.7725 / 49.6 | element 2 |
| 4 | -28.785 | 1.4 | 1.62004 / 36.3 | element 3 |
| 5 | -351.552 | 6.436 | air |  |
| 6 | infinity | 7.022 | air | stop |
| 7 | -17.954 | 1.3 | 1.72825 / 28.5 | element 4 |
| 8 | 89.751 | 0.252 | air |  |
| 9 | 144.336 | 4.626 | 1.804 / 46.6 | element 5 |
| 10 | -26.316 | 0.1 | air |  |
| 11 | -85.307 | 3.187 | 1.6691 / 55.4 | element 6, asphere |
| 12 | -27.79 | 37.3917 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -1.36E-05 | -2.943E-09 | -5.972E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | the lens table of Embodiment 5 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US006384987_Example05P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
