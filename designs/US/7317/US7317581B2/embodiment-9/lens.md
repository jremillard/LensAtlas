# Camera lens, 10 elements, 10.36 mm, f/3.6

- lens: US7317581B2/embodiment-9
- source: US7317581B2
- example: Embodiment 9 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.36
- f_number: 3.6
- half_field_deg: 86.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PENTAX Corporation from the patent "Fisheye lens system and a fisheye zoom lens
system". It has 10 elements with spherical surfaces only. The focal length is 10.36 mm at f/3.6,
with a half field of 86.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 11. The lens table prints only the whole space. The Zemax file has the
  stop 1.5 behind surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 86.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.388 | 1.9 | 1.6968 / 55.5 | element 1 |
| 2 | 21 | 10.88 | air |  |
| 3 | 64 | 1.5 | 1.7725 / 49.6 | element 2 |
| 4 | 15.117 | 7.4 | air |  |
| 5 | -141.5 | 1.5 | 1.883 / 40.8 | element 3 |
| 6 | 24.33 | 0.7 | air |  |
| 7 | 21.4 | 9.7 | 1.71736 / 29.5 | element 4 |
| 8 | -15.898 | 1.5 | 1.883 / 40.8 | element 5 |
| 9 | -76.53 | 13.6 | air |  |
| 10 | 44.435 | 7 | 1.66998 / 39.3 | element 6 |
| 11 | -430.16 | 3 | air |  |
| 12 | 33.6 | 7.44 | 1.497 / 81.6 | element 7 |
| 13 | -11.78 | 2.81 | 1.883 / 40.8 | element 8 |
| 14 | -28.09 | 1 | air |  |
| 15 | -185.512 | 2.98 | 1.76182 / 26.5 | element 9 |
| 16 | 33.66 | 0.45 | air |  |
| 17 | 85 | 2.97 | 1.6968 / 55.5 | element 10 |
| 18 | -20.382 | 39.63 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.36 | mm | 0.0414 | printed | the lens table of Embodiment 9 |
| bf | paraxial focus from the last surface of the table |  | 39.63 | mm | 0.159 | printed | the lens table of Embodiment 9 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US007317581_Example09P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- The text prints the radius of surface 15 with the other sign. With the sign used here, which is
  that of the Zemax file, the printed focal length follows.
