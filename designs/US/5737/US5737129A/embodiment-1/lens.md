# Zoom lens, 10 elements, 28.809 to 67.212 mm, f/3.97 to 7

- lens: US5737129A/embodiment-1
- source: US5737129A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.809 to 67.212
- f_number: 3.97 to 7
- half_field_deg: 37.34 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 28.809 to 67.212 mm at f/3.97 to 7, with a half field
of 37.34 to 17.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d20 |
|---|---|---|---|---|---|
| 1 | 28.8095 | 3.97 | 37.345 | 19.9552 | 18.9477 |
| 2 | 47.372 | 5.43 | 23.9 | 7.5865 | 30.3564 |
| 3 | 67.2116 | 7 | 17.4 | 1.92 | 42.5501 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.3724 | 1.408 | 1.79668 / 45.37 | element 1 |
| 2 | 17.7251 | 3.456 | air |  |
| 3 | 43.0885 | 1.28 | 1.79668 / 45.37 | element 2 |
| 4 | 22.3649 | 2.304 | air |  |
| 5 | 20.8322 | 3.84 | 1.7552 / 27.61 | element 3 |
| 6 | 48.3638 | d6 | air |  |
| 7 | 23.4195 | 2.56 | 1.62041 / 60.14 | element 4 |
| 8 | -1538.6685 | 1.92 | air |  |
| 9 | 16.8352 | 4.48 | 1.58913 / 61.09 | element 5 |
| 10 | -21.9271 | 1.92 | 1.80458 / 25.5 | element 6 |
| 11 | -78.5857 | 0.64 | air |  |
| 12 | -27.164 | 1.28 | 1.80384 / 33.89 | element 7 |
| 13 | 19.695 | 0.64 | air |  |
| 14 | 32.779 | 2.304 | 1.62588 / 35.7 | element 8 |
| 15 | -18.1778 | 0.64 | air |  |
| 16 | infinity | 4.48 | air | stop |
| 17 | -21.8111 | 2.304 | 1.7552 / 27.61 | element 9 |
| 18 | -15.9148 | 4.48 | air |  |
| 19 | -10.1409 | 1.536 | 1.79668 / 45.37 | element 10 |
| 20 | -27.8518 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8095 | mm | 0.115 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.9477 | mm | 0.0758 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 47.372 | mm | 0.189 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.3564 | mm | 0.121 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 67.2116 | mm | 0.269 | printed | the lens table of Embodiment 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.5501 | mm | 0.17 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05737129-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
