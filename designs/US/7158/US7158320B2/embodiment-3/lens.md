# Zoom lens, 14 elements, 103.35 to 291.85 mm, f/4.65 to 5.81

- lens: US7158320B2/embodiment-3
- source: US7158320B2
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103.35 to 291.85
- f_number: 4.65 to 5.81
- half_field_deg: 11.8 to 4.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus
including the same". It has 14 elements with spherical surfaces only. The focal length is 103.35 to
291.85 mm at f/4.65 to 5.81, with a half field of 11.8 to 4.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d15 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 103.35 | 4.65 | 11.8 | 3.18 | 25.9 | 3.28 | 26.73 | 44.5079 |
| 2 | 173.68 | 5.21 | 7.1 | 29.07 | 10.05 | 19.13 | 17.28 | 53.9639 |
| 3 | 291.85 | 5.81 | 4.25 | 51.68 | 2.66 | 26.53 | 1.73 | 69.4988 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.517 | 2.7 | 1.805181 / 25.4 | element 1 |
| 2 | 110.315 | 0.1 | 1.72104 / 12.55 | element 2 |
| 3 | 94.141 | 7.4 | 1.51633 / 64.2 | element 3 |
| 4 | -241.704 | 0.2 | air |  |
| 5 | 63.269 | 4.4 | 1.48749 / 70.2 | element 4 |
| 6 | 125.749 | d6 | air |  |
| 7 | -70.692 | 1.4 | 1.834807 / 42.7 | element 5 |
| 8 | 37.864 | 3.6 | air |  |
| 9 | 46.573 | 3.5 | 1.846658 / 23.9 | element 6 |
| 10 | 5731.432 | d10 | air |  |
| 11 | infinity | 5.03 | air | stop |
| 12 | -244.087 | 1.6 | 1.846658 / 23.9 | element 7 |
| 13 | 114.052 | 2.6 | air |  |
| 14 | 108.677 | 4.8 | 1.603112 / 60.7 | element 8 |
| 15 | -44.123 | d15 | air |  |
| 16 | 76.581 | 5.5 | 1.48749 / 70.2 | element 9 |
| 17 | -41.037 | 1.8 | 1.834 / 37.2 | element 10 |
| 18 | -183.385 | 0.2 | air |  |
| 19 | 70.476 | 3.4 | 1.607289 / 49.2 | element 11 |
| 20 | -215.479 | d20 | air |  |
| 21 | -246.027 | 1.1 | 1.834807 / 42.7 | element 12 |
| 22 | 41.908 | 1 | air |  |
| 23 | 423.592 | 1.2 | 1.834807 / 42.7 | element 13 |
| 24 | 23.142 | 3.2 | 1.784718 / 25.7 | element 14 |
| 25 | 204.169 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.35 | mm | 0.413 | printed | the lens table of Embodiment 3 |
| f_2 | focal length | position 2 | 173.68 | mm | 0.695 | printed | the lens table of Embodiment 3 |
| f_3 | focal length | position 3 | 291.85 | mm | 1.17 | printed | the lens table of Embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US007158320_Example03P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to these angles.
- Aperture: the plots of the patent are labelled with these F-numbers.
