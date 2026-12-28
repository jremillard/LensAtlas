# Telephoto lens, 9 elements, 105 mm, f/2.86

- lens: US4986643A/embodiment-5
- source: US4986643A
- example: Embodiment 5 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 105
- f_number: 2.86
- half_field_deg: 11.65
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Lens system capable of close-up
photographing". It has 9 elements with spherical surfaces only. The focal length is 105 mm at
f/2.86, with a half field of 11.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 17.52 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.543 | 4.2 | 1.6935 / 53.7 | element 1 |
| 2 | 2391.236 | 1.2 | air |  |
| 3 | 32.311 | 5.4 | 1.717 / 48.1 | element 2 |
| 4 | 71.416 | 1.8 | air |  |
| 5 | 109.137 | 1.8 | 1.6727 / 32.2 | element 3 |
| 6 | 24.231 | 22.982 | air |  |
| 7 | -24.186 | 1.8 | 1.62588 / 35.7 | element 4 |
| 8 | infinity | 6.6 | 1.6935 / 53.7 | element 5 |
| 9 | -34.964 | 0.2 | air |  |
| 10 | 720.029 | 4.2 | 1.6935 / 53.7 | element 6 |
| 11 | -51.038 | 3.807 | air |  |
| 12 | -406.62 | 3.6 | 1.80458 / 25.5 | element 7 |
| 13 | -62.284 | 6.1 | air |  |
| 14 | -46.683 | 1.5 | 1.80454 / 39.6 | element 8 |
| 15 | 52.19 | 10 | air |  |
| 16 | 56.017 | 5.3 | 1.5168 / 64.1 | element 9 |
| 17 | -153.69 | 43.966 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 105 | mm | 0.42 | printed | the lens table of Embodiment 5 |
| bf | paraxial focus from the last surface of the table |  | 43.966 | mm | 0.176 | printed | the lens table of Embodiment 5 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004986643_Example05_Tale72.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d6 = 22.982, 19.805, 17.682; d11 = 3.807, 31.432, 56.809; d15 = 10, 7.238, 10.
