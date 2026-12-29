# Camera lens, 6 elements, 67.74 mm, f/2.5

- lens: US7542219B2/embodiment-1
- source: US7542219B2
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 67.74
- f_number: 2.5
- half_field_deg: 12.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Hoya Corporation from the patent "Intermediate telephoto lens system". It has 6
elements with spherical surfaces only. The focal length is 67.74 mm at f/2.5, with a half field of
12.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 6.561 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.47 | 4.39 | 1.69799 / 55.5 | element 1 |
| 2 | 112.728 | 0.17 | air |  |
| 3 | 19.182 | 4.08 | 1.68159 / 57.5 | element 2 |
| 4 | 33.855 | 3.8 | air |  |
| 5 | 40.345 | 1.15 | 1.79425 / 25.5 | element 3 |
| 6 | 13.258 | 9.34 | air |  |
| 7 | -25.121 | 1 | 1.67648 / 44 | element 4 |
| 8 | -91.171 | 1.6 | 1.54354 / 60.1 | element 5 |
| 9 | -46.171 | 2.8 | air |  |
| 10 | 112.557 | 2.4 | 1.801 / 35 | element 6 |
| 11 | -49.502 | 37.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 67.74 | mm | 0.271 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 37.8 | mm | 0.151 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US007542219_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent has the variable diaphragm 2.779 in front of surface 7. A second diaphragm with a fixed
  opening stands 0.5 in front of surface 10.
