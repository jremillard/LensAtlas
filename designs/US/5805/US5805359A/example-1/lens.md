# Camera lens, 8 elements, 28.25 mm, f/2.85

- lens: US5805359A/example-1
- source: US5805359A
- example: Example 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.25
- f_number: 2.85
- half_field_deg: 37.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 8
elements and 2 aspheric surfaces. The focal length is 28.25 mm at f/2.85, with a half field of 37.55
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.7477 | 2 | 1.52249 / 59.79 | element 1 |
| 2 | 20.2273 | 13.505 | air |  |
| 3 | 31.8802 | 2.2 | 1.7725 / 49.6 | element 2, asphere |
| 4 | 17.356 | 0.626 | air |  |
| 5 | 17.947 | 5 | 1.7725 / 49.6 | element 3 |
| 6 | -18.0589 | 0.85 | 1.58267 / 46.33 | element 4 |
| 7 | 61.2202 | 3.461 | air |  |
| 8 | infinity | 3.46 | air | stop |
| 9 | -175.6281 | 2 | 1.623645 / 36.54 | element 5 |
| 10 | 30.8634 | 5.362 | 1.744 / 44.79 | element 6 |
| 11 | -10.2656 | 2.749 | 1.80518 / 25.48 | element 7 |
| 12 | -21.9822 | 12.771 | air |  |
| 13 | -12.5639 | 1.65 | 1.48749 / 70.21 | element 8, asphere |
| 14 | -28.6432 | 9.8703 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.0326E-05 | -9.7541E-08 | 1.8268E-10 | -1.9504E-12 |
| 13 | 0.0208 | -5.3251E-05 | 1.068E-06 | -1.0632E-08 | 4.8187E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.25 | mm | 0.113 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05805359-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
