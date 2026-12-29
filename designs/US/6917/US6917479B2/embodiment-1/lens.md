# Camera lens, 4 elements, 4.5 mm, f/2.82

- lens: US6917479B2/embodiment-1
- source: US6917479B2
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- f_number: 2.82
- half_field_deg: 30.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Techwin Co., Ltd. from the patent "Photographing lens". It has 4 elements
and 4 aspheric surfaces. The focal length is 4.5 mm at f/2.82, with a half field of 30.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.504 | 1.26 | 1.806 / 46.5 | element 1 |
| 2 | -8.721 | 0.47 | air |  |
| 3 | -2.5 | 0.5 | 1.847 / 23.8 | element 2 |
| 4 | 16.542 | 0.17 | air |  |
| 5 | -13.967 | 1.69 | 1.743 / 49.3 | element 3, asphere |
| 6 | -2.093 | 0.1 | air | asphere |
| 7 | 2.572 | 0.8 | 1.525 / 56.4 | element 4, asphere |
| 8 | 1.947 | 1.39 | air | asphere |
| 9 | infinity | 0.5 | 1.517 / 64.2 |  |
| 10 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.60073E-02 | -8.22184E-03 | 1.25395E-03 | 0 |
| 6 | -5.182678 | -5.51418E-02 | 1.50488E-02 | -3.28615E-03 | 2.55345E-04 |
| 7 | 0 | -4.91192E-02 | -7.5578E-03 | 2.38448E-03 | -3.05757E-04 |
| 8 | -1.85383 | -5.78054E-02 | 2.50117E-03 | 5.20886E-04 | -7.42182E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06917479-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also lists a plane surface 0.15 in front of surface 1.
