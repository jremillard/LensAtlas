# Camera lens, 7 elements, 24.401 mm, f/3.62

- lens: US8107174B2/example-4
- source: US8107174B2
- example: Example 4 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.401
- f_number: 3.62
- half_field_deg: 42.31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide-angle lens, imaging apparatus, and method
for manufacturing wide-angle lens". It has 7 elements and one aspheric surface. The focal length is
24.401 mm at f/3.62, with a half field of 42.31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.0478 | 1 | 1.755 / 52.29 | element 1 |
| 2 | 7.9274 | 3 | air |  |
| 3 | 10.0991 | 1 | 1.58913 / 61.18 | element 2 |
| 4 | 6.8029 | 4 | air | asphere |
| 5 | 32.0272 | 3 | 1.71736 / 29.52 | element 3 |
| 6 | -43.9577 | 1 | air |  |
| 7 | 32.6637 | 5 | 1.48749 / 70.45 | element 4 |
| 8 | -11.6735 | 0.5 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | -17.5914 | 1.5 | 1.90366 / 31.27 | element 5 |
| 11 | 26.5782 | 1 | air |  |
| 12 | -56.3638 | 2.5 | 1.59319 / 67.87 | element 6 |
| 13 | -12.4855 | 0.1 | air |  |
| 14 | -31.8451 | 2 | 1.603 / 65.47 | element 7 |
| 15 | -14.5224 | 37.978 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.1911 | -3.2349E-05 | 7.0644E-08 | -1.2501E-07 | 3.4516E-09 | -6.0254E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.401 | mm | 0.0976 | printed | the lens table of Example 4 |
| bf | paraxial focus from the last surface of the table |  | 37.978 | mm | 0.152 | printed | the lens table of Example 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08107174-4.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
