# Camera lens, 12 elements, 195 mm, f/2

- lens: US5490014A/embodiment-1
- source: US5490014A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 195
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "High-aperture-ratio inner-focus telephoto lens".
It has 12 elements with spherical surfaces only. The focal length is 195 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.75 | 11.5 | 1.49782 | element 1 |
| 2 | -1205.785 | 0.3 | air |  |
| 3 | 142.017 | 14.5 | 1.49782 | element 2 |
| 4 | -320.577 | 2 | air |  |
| 5 | -307.636 | 3.7 | 1.7495 | element 3 |
| 6 | 280.469 | 1 | air |  |
| 7 | 136.923 | 8 | 1.49782 | element 4 |
| 8 | 348.636 | 30.9 | air |  |
| 9 | 121.116 | 3.9 | 1.64 | element 5 |
| 10 | 41.001 | 15 | 1.59319 / 11 | element 6 |
| 11 | 178.431 | 18.7714 | air |  |
| 12 | -1353.905 | 6 | 1.84666 / 13 | element 7 |
| 13 | -105.258 | 3 | 1.5168 / 14 | element 8 |
| 14 | 76.392 | 7.1 | air |  |
| 15 | -104.451 | 3.5 | 1.4645 / 16 | element 9 |
| 16 | 61.871 | 10.003 | air |  |
| 17 | 1692.861 | 7.5 | 1.6935 / 18 | element 10, stop |
| 18 | -47.031 | 2.5 | 1.74 / 19 | element 11 |
| 19 | -306.591 | 0.3 | air |  |
| 20 | 129.809 | 6 | 1.77279 / 21 | element 12 |
| 21 | -165.858 | 55.6491 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 195 | mm | 0.78 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05490014-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
