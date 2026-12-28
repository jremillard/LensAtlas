# Camera lens, 8 elements, 100 mm, f/1.2

- lens: US4364644A/example-1
- source: US4364644A
- example: Example 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.2
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Gauss type large aperture photographic
objective". It has 8 elements and one aspheric surface. The focal length is 100 mm at f/1.2, with a
half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 15 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.673 | 8.682 | 1.804 / 46.6 | element 1 |
| 2 | 416.217 | 0.291 | air |  |
| 3 | 78.3267 | 22.87 | 1.744 / 44.7 | element 2, asphere |
| 4 | 384.362 | 3.992 | 1.63636 / 35.4 | element 3 |
| 5 | 41.6885 | 30.851 | air |  |
| 6 | -37.8277 | 2.326 | 1.80518 / 25.4 | element 4 |
| 7 | 720.81 | 17.328 | 1.816 / 46.6 | element 5 |
| 8 | -64.003 | 0.291 | air |  |
| 9 | -316.428 | 7.752 | 1.883 / 40.8 | element 6 |
| 10 | -85.8858 | 0.194 | air |  |
| 11 | 1219.053 | 6.492 | 1.7725 / 49.6 | element 7 |
| 12 | -158.904 | 0.388 | air |  |
| 13 | 745.854 | 3.488 | 1.62299 / 58.2 | element 8 |
| 14 | -1221.648 | 71.2713 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.172337E-07 | 6.303928E-11 | -6.621355E-14 | 2.08995E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04364644-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 7: 17.328 here, 17.3305 there.
- The Zemax file is 0.47999 times as large as the lens in the patent.
