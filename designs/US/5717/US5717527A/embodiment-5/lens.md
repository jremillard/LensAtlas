# Zoom lens, 18 elements, 72.099 to 174.588 mm

- lens: US5717527A/embodiment-5
- source: US5717527A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.099 to 174.588
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 18 elements with spherical
surfaces only. The focal length is 72.099 to 174.588 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23, as in the Zemax file.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d17 | d22 | d33 |
|---|---|---|---|---|---|---|
| 1 | 72.0993 | not given | not given | 2.14865 | 40.42375 | 52.28636 |
| 2 | 104.99706 | not given | not given | 9.07345 | 24.71704 | 61.06827 |
| 3 | 174.58781 | not given | not given | 16.483 | 2.65201 | 75.72373 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.6601 | 2.5 | 1.7847 | element 1 |
| 2 | 46.1863 | 3.7 | air |  |
| 3 | 85.2724 | 8.2 | 1.80458 | element 2 |
| 4 | -109.4798 | 0.1 | air |  |
| 5 | 301.6851 | 1.8 | 1.64 | element 3 |
| 6 | 47 | 9.9 | air |  |
| 7 | -44.4511 | 1.8 | 1.80384 | element 4 |
| 8 | -148.8178 | 0.1 | air |  |
| 9 | 82.7586 | 3.9 | 1.74 | element 5 |
| 10 | 185.5582 | 2.62544 | air |  |
| 11 | 80.1395 | 4.5 | 1.77279 / 12 | element 6 |
| 12 | -230.869 | 0.1 | air |  |
| 13 | 131.2066 | 1.8 | 1.74 / 14 | element 7 |
| 14 | 34.7685 | 6.9 | 1.49782 / 15 | element 8 |
| 15 | -227.2212 | 0.1 | air |  |
| 16 | 57.9478 | 3.5 | 1.64 / 17 | element 9 |
| 17 | 198.8407 | d17 | air |  |
| 18 | -634.3708 | 1.6 | 1.77279 / 19 | element 10 |
| 19 | 24.1129 | 4.2 | 1.7847 / 20 | element 11 |
| 20 | 77.0897 | 2.1 | air |  |
| 21 | -88.6913 | 1.6 | 1.6968 / 22 | element 12 |
| 22 | 88.6913 | d22 | air |  |
| 23 | infinity | 1 | air | stop |
| 24 | 208.1505 | 3.4 | 1.64 / 25 | element 13 |
| 25 | -75.7259 | 0.1 | air |  |
| 26 | 28.8092 | 6.8 | 1.48749 / 27 | element 14 |
| 27 | -38.4094 | 1.4 | 1.80384 / 28 | element 15 |
| 28 | 38.4094 | 4.8 | 1.48749 / 29 | element 16 |
| 29 | 893.946 | 13.4 | air |  |
| 30 | 251.6073 | 4.3 | 1.74077 / 31 | element 17 |
| 31 | -44.6108 | 16.7 | air |  |
| 32 | -24.1183 | 1.4 | 1.79668 / 33 | element 18 |
| 33 | -90.5006 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.0993 | mm | 0.288 | printed | the lens table of Embodiment 5 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 52.28636 | mm | 0.209 | printed | the lens table of Embodiment 5 |
| f_2 | focal length | position 2 | 104.99706 | mm | 0.42 | printed | the lens table of Embodiment 5 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 61.06827 | mm | 0.244 | printed | the lens table of Embodiment 5 |
| f_3 | focal length | position 3 | 174.58781 | mm | 0.698 | printed | the lens table of Embodiment 5 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 75.72373 | mm | 0.303 | printed | the lens table of Embodiment 5 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005717527_Example05_Tale18.zmx` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
