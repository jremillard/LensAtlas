# Zoom lens, 16 elements, 51.35 to 131.5 mm, f/3.5

- lens: US4497547A/embodiment-1
- source: US4497547A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.35 to 131.5
- f_number: 3.5
- half_field_deg: 23.63 to 9.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 51.35 to 131.5 mm at f/3.5, with a half field of 23.63 to 9.03
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 14, at the distance s14 in the table, from the Zemax file. The patent
  prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | s14 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 51.35 | 3.5 | 23.63 | 2.956 | 27.727 | 9.846 | 8.846 | 39.997 |
| 2 | 90 | 3.5 | 13.3 | 24.277 | 6.833 | 9.418 | 8.418 | 39.997 |
| 3 | 131.5 | 3.5 | 9.03 | 35.427 | 2.852 | 2.251 | 1.251 | 39.997 |

The spaces d change between the positions. Their numbers are those of the surface before them. s14 is
the part of d14 in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.858 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 49.02 | 8 | 1.6779 / 55.6 | element 2 |
| 3 | 214.552 | 0.1 | air |  |
| 4 | 75.769 | 5 | 1.66672 / 48.4 | element 3 |
| 5 | 691.304 | d5 | air |  |
| 6 | -708.168 | 1.25 | 1.6968 / 55.6 | element 4 |
| 7 | 22.809 | 5 | air |  |
| 8 | -175.109 | 1.15 | 1.78797 / 47.5 | element 5 |
| 9 | 87.266 | 0.5 | air |  |
| 10 | 35.758 | 3.1 | 1.80518 / 25.4 | element 6 |
| 11 | 165.776 | d11 | air |  |
| 12 | -51.423 | 1.15 | 1.67025 / 57.6 | element 7 |
| 13 | 81.327 | 2.95 | 1.67163 / 38.9 | element 8 |
| 14 | -169.527 | d14 | air |  |
| 15 | 174.041 | 3.25 | 1.713 / 54 | element 9 |
| 16 | -63.18 | 0.1 | air |  |
| 17 | 50.356 | 5 | 1.56384 / 60.8 | element 10 |
| 18 | -70.071 | 1.1 | 1.79631 / 41 | element 11 |
| 19 | 229.755 | 0.1 | air |  |
| 20 | 25.187 | 5.6 | 1.51823 / 59 | element 12 |
| 21 | -745.542 | 1 | air |  |
| 22 | -262.417 | 2 | 1.79504 / 28.6 | element 13 |
| 23 | 37.552 | 10.15 | air |  |
| 24 | 111.689 | 3 | 1.5168 / 64.1 | element 14 |
| 25 | -97.52 | 20.85 | air |  |
| 26 | -18.386 | 2 | 1.67003 / 47.1 | element 15 |
| 27 | -31.592 | 0.1 | air |  |
| 28 | 941.473 | 4.55 | 1.70154 / 41 | element 16 |
| 29 | -72.586 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.35 | mm | 0.205 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.997 | mm | 0.16 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 90 | mm | 0.36 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.997 | mm | 0.16 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 131.5 | mm | 0.526 | printed | the lens table of Embodiment 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.997 | mm | 0.16 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004497547_Example01_Tale61.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- The text prints the radius of surface 22 with the other sign. With the sign used here, which is
  that of the Zemax file, the printed focal length follows.
- Field: the plots of the patent are labelled up to these angles.
