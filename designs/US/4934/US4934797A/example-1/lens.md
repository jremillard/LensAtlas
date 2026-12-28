# Camera lens, 12 elements, 100 mm, f/2

- lens: US4934797A/example-1
- source: US4934797A
- example: Example 1 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 42.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle lens system of a
retrofocus type". It has 12 elements and one aspheric surface. The focal length is 100 mm at f/2,
with a half field of 42.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: in the space behind surface 13. The lens table prints only the whole space. The Zemax file has the
  stop 12.66 behind surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1270.22 | 11.89 | 1.6968 / 55.5 | element 1 |
| 2 | 11749.505 | 0.41 | air |  |
| 3 | 280.53 | 7.15 | 1.8061 / 40.9 | element 2 |
| 4 | 91.556 | 30.52 | air |  |
| 5 | 746.731 | 13.29 | 1.72916 / 54.7 | element 3 |
| 6 | -746.731 | 16.35 | air |  |
| 7 | 226.247 | 5.31 | 1.7432 / 49.3 | element 4 |
| 8 | 84.478 | 49.62 | air |  |
| 9 | 125.329 | 31.03 | 1.80518 / 25.4 | element 5 |
| 10 | -540.04 | 10.21 | air |  |
| 11 | -3437.1 | 29.13 | 1.7432 / 49.3 | element 6 |
| 12 | -66.836 | 6.53 | 1.80518 / 25.4 | element 7 |
| 13 | -130.204 | 18.38 | air |  |
| 14 | -115.891 | 0.41 | 1.5201 / 50.8 | element 8, asphere |
| 15 | -115.891 | 8.17 | 1.78472 / 25.7 | element 9 |
| 16 | 219.01 | 10.56 | air |  |
| 17 | -302.042 | 6.12 | 1.80518 / 25.4 | element 10 |
| 18 | 285.971 | 25.85 | 1.7725 / 49.6 | element 11 |
| 19 | -107.758 | 0.41 | air |  |
| 20 | -219.73 | 17.14 | 1.6968 / 55.5 | element 12 |
| 21 | -101.248 | 149.8647 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 14 | 0 | -8.63E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04934797-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file is 0.36 times as large as the lens in the patent.
