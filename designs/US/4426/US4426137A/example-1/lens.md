# Camera lens, 6 elements, 100 mm, f/2.5

- lens: US4426137A/example-1
- source: US4426137A
- example: Example 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.5
- half_field_deg: 14.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Gauss type photographic lens". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/2.5, with a half field of
14.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 13 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.58 | 5.53 | 1.7481 / 52.06 | element 1 |
| 2 | 165.4 | 0.12 | air |  |
| 3 | 37.47 | 12.53 | 1.67025 / 57.58 | element 2 |
| 4 | 463.86 | 7.25 | 1.62004 / 36.35 | element 3 |
| 5 | 23.59 | 25.799 | air |  |
| 6 | -28.6 | 1.84 | 1.75692 / 31.7 | element 4 |
| 7 | 479.12 | 7.62 | 1.744 / 45.06 | element 5 |
| 8 | -38.98 | 9.828 | air |  |
| 9 | 229.12 | 5.53 | 1.79668 / 45.52 | element 6 |
| 10 | -82.33 | 49.174 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 49.174 | mm | 0.197 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04426137-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
