# Wide-angle lens, 8 elements, 2.88 mm, f/0.8

- lens: US5724195A/embodiment-1
- source: US5724195A
- example: Embodiment 1 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 0.8
- half_field_deg: 62.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Fast super wide-angle lens
system". It has 8 elements and one aspheric surface. The focal length is 2.88 mm at f/0.8, with a
half field of 62.3 degrees.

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
- Half field: 62.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.431 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 12.48 | 13.92 | air |  |
| 3 | 49.884 | 1.22 | 1.83481 / 42.7 | element 2 |
| 4 | 7.548 | 2.23 | air |  |
| 5 | -25.288 | 1.2 | 1.80023 / 29.2 | element 3 |
| 6 | 7.403 | 4.65 | 1.84666 / 23.8 | element 4 |
| 7 | -15.916 | 5.94 | air |  |
| 8 | infinity | 4.87 | air | stop |
| 9 | 55.036 | 3.84 | 1.7432 / 49.3 | element 5 |
| 10 | -29.471 | 2.11 | air |  |
| 11 | -506.763 | 1.2 | 1.84666 / 23.8 | element 6 |
| 12 | 8.976 | 7 | 1.764 / 49 | element 7 |
| 13 | -31.908 | 0.96 | air |  |
| 14 | 11.969 | 5.7 | 1.66625 / 55.2 | element 8, asphere |
| 15 | -46.478 | 3.7 | air |  |
| 16 | infinity | 5.7 | 1.49782 / 66.8 |  |
| 17 | infinity | 0.0029 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -3.886E-05 | -7.6296E-07 | 4.8918E-09 | -9.4415E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05724195-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d16 = 1, 46.431, 1.5, 1.7725, 49.6, 2, 12.48, 13.92.
