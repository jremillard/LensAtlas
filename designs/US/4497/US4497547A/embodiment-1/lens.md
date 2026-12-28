# Camera lens, 16 elements, 51.35 mm, f/3.5

- lens: US4497547A/embodiment-1
- source: US4497547A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.35
- f_number: 3.5
- half_field_deg: 23.63
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 51.35 mm at f/3.5, with a half field of 23.63 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 14. The lens table prints only the whole space. The Zemax file has the
  stop 8.846 behind surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.63 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.858 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 49.02 | 8 | 1.6779 / 55.6 | element 2 |
| 3 | 214.552 | 0.1 | air |  |
| 4 | 75.769 | 5 | 1.66672 / 48.4 | element 3 |
| 5 | 691.304 | 2.956 | air |  |
| 6 | -708.168 | 1.25 | 1.6968 / 55.6 | element 4 |
| 7 | 22.809 | 5 | air |  |
| 8 | -175.109 | 1.15 | 1.78797 / 47.5 | element 5 |
| 9 | 87.266 | 0.5 | air |  |
| 10 | 35.758 | 3.1 | 1.80518 / 25.4 | element 6 |
| 11 | 165.776 | 27.727 | air |  |
| 12 | -51.423 | 1.15 | 1.67025 / 57.6 | element 7 |
| 13 | 81.327 | 2.95 | 1.67163 / 38.9 | element 8 |
| 14 | -169.527 | 9.846 | air |  |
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
| 29 | -72.586 | 39.9977 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.35 | mm | 0.205 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004497547_Example01_Tale61.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- The text prints the radius of surface 22 with the other sign. With the sign used here, which is
  that of the Zemax file, the printed focal length follows.
