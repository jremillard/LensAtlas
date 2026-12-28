# Camera lens, 4 elements, 8 mm, f/2.8

- lens: US7154681B2/embodiment-1
- source: US7154681B2
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Subminiature optical system".
It has 4 elements and 4 aspheric surfaces. The focal length is 8 mm at f/2.8, with a half field of
30 degrees.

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
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.93233 | 2.6 | 1.8042 / 46.5 | element 1 |
| 2 | -3.68278 | 0.22 | 1.8052 / 25.5 | element 2 |
| 3 | -64.16896 | 0.617214 | air |  |
| 4 | -2.26731 | 1.48296 | 1.53 / 56 | element 3, asphere |
| 5 | -2.85858 | 0.834626 | air | asphere |
| 6 | -872.8189 | 2.598194 | 1.53 / 56 | element 4, asphere |
| 7 | 11.89598 | 0.643065 | air | asphere |
| 8 | infinity | 0.55 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.385585 | air |  |
| 10 | infinity | 0.55 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.385585 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -3.036816 | 7.12347E-03 | 1.28251E-03 | -3.9201E-04 | 2.74804E-05 |
| 5 | -1.27297 | 3.16559E-02 | -2.06908E-03 | 1.35497E-04 | -2.71882E-06 |
| 6 | -27424.34265 | 1.24892E-02 | -3.07594E-03 | 3.19345E-04 | -1.54128E-05 |
| 7 | -95.01316 | 1.38854E-03 | -5.67442E-04 | 3.30566E-05 | -1.00075E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.385585 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07154681-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 0.406916). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The patent also lists a plane stop 0.699894 in front of surface 1. Use that place for the stop.
