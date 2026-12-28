# Camera lens, 4 elements, 5.7 mm, f/2.85

- lens: US6476982B1/embodiment-1
- source: US6476982B1
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.7
- f_number: 2.85
- half_field_deg: 30.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Casio Computer Co., Ltd. from the patent "Photographing lens system". It has 4
elements and 4 aspheric surfaces. The focal length is 5.7 mm at f/2.85, with a half field of 30.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.695 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.663 | 1.56 | 1.835 / 42.98 | element 1 |
| 2 | -3.704 | 0.81 | 1.74077 / 27.76 | element 2 |
| 3 | 4.756 | 0.64 | air |  |
| 4 | -3.704 | 1.21 | 1.49241 / 57.93 | element 3, asphere |
| 5 | -2.503 | 0.03 | air | asphere |
| 6 | 4.599 | 1.24 | 1.49241 / 57.93 | element 4, asphere |
| 7 | 3.336 | 0.69 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 9 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -23.8604 | -4.09849E-02 | 6.16592E-03 | 0 | 0 |
| 5 | -7.38406 | -3.81281E-02 | 5.04072E-03 | 6.07261E-04 | 6.88523E-05 |
| 6 | 2.25228 | -3.53667E-02 | 2.03259E-03 | 6.85038E-05 | -3.86813E-05 |
| 7 | -11.5784 | -4.98743E-03 | -2.64256E-03 | 3.74355E-04 | -2.29586E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.7 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06476982-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent has two planes in front of surface 1: the aperture stop 0.66 in front of it, and
  another one 0.46 in front. Use the first as the stop.
