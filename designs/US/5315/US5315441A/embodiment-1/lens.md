# Camera lens, 11 elements, 28.621 mm, f/1.41

- lens: US5315441A/embodiment-1
- source: US5315441A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.621
- f_number: 1.41
- half_field_deg: 37.69
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Inverse telephoto large aperture wide angle
lens". It has 11 elements and one aspheric surface. The focal length is 28.621 mm at f/1.41, with a
half field of 37.69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: in the space behind surface 11. The lens table prints only the whole space. The Zemax file has the
  stop 5 behind surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.685 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.23 | 2 | 1.5168 / 64.1 | element 1 |
| 2 | 25.126 | 13.9 | air |  |
| 3 | 89.207 | 4.7 | 1.77279 / 49.4 | element 2 |
| 4 | -164.124 | 0.1 | air |  |
| 5 | 87.119 | 1.5 | 1.48749 / 70.4 | element 3 |
| 6 | 23.125 | 7.9 | air |  |
| 7 | -49.577 | 9 | 1.5186 / 69.9 | element 4 |
| 8 | -15.69 | 1.5 | 1.51454 / 54.6 | element 5 |
| 9 | 462.539 | 0.2 | air |  |
| 10 | 33.228 | 9 | 1.80411 / 46.5 | element 6 |
| 11 | -85.405 | 12.55 | air |  |
| 12 | -23.276 | 3.6 | 1.7481 / 52.3 | element 7 |
| 13 | -19.731 | 1 | 1.7552 / 27.6 | element 8 |
| 14 | -568.331 | 1 | air |  |
| 15 | -122.249 | 3.5 | 1.77279 / 49.4 | element 9 |
| 16 | -46.473 | 0.5 | air | asphere |
| 17 | 722.991 | 9.3 | 1.80411 / 46.5 | element 10 |
| 18 | -21 | 1.5 | 1.86074 / 23 | element 11 |
| 19 | -28.251 | 38.1031 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0.974 | 1.644E-05 | 1.61E-08 | 1.721E-11 | -6.229E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.6208 | mm | 0.114 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 38.1031 | mm | 0.152 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05315441-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d2 = 13.9, 10.3752; d11 = 12.55, 12.1975; d16 = 0.5, 0.8525.
