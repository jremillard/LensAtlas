# Zoom lens, 11 elements, 25.5 mm, f/4

- lens: US4189212A/example-8
- source: US4189212A
- example: Example 8 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.5
- f_number: 4
- half_field_deg: 40.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Wide angle zoom lens system". It has 11 elements
with spherical surfaces only. The focal length is 25.5 mm at f/4, with a half field of 40.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 15. The lens table prints only the whole space. The Zemax file has the
  stop 1 behind surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80 | 3.5 | 1.77279 / 49.4 | element 1 |
| 2 | 32.471 | 10 | air |  |
| 3 | -630 | 5 | 1.60342 / 38 | element 2 |
| 4 | -70.3 | 0.1 | air |  |
| 5 | -217.401 | 3.3 | 1.80279 / 46.8 | element 3 |
| 6 | 38.907 | 18.9 | air |  |
| 7 | 57.924 | 3.6 | 1.80518 / 25.5 | element 4 |
| 8 | 106.702 | 35.412 | air |  |
| 9 | 56.8 | 2.9 | 1.53172 / 48.9 | element 5 |
| 10 | -86.7 | 1.2 | 1.80518 / 25.5 | element 6 |
| 11 | -219.5 | 0.1 | air |  |
| 12 | 31.648 | 4 | 1.50137 / 56.5 | element 7 |
| 13 | 201 | 0.1 | air |  |
| 14 | 21.636 | 6.8 | 1.50137 / 56.5 | element 8 |
| 15 | 72.7 | 3.8 | air |  |
| 16 | -2100 | 2.4 | 1.79504 / 28.4 | element 9 |
| 17 | 16.739 | 1.9 | air |  |
| 18 | 185 | 3.8 | 1.4645 / 65.8 | element 10 |
| 19 | -57.432 | 0.1 | air |  |
| 20 | 174.5 | 2.3 | 1.50137 / 56.5 | element 11 |
| 21 | -58.829 | 39.612 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.5 | mm | 0.102 | printed | the lens table of Example 8 |
| bf | paraxial focus from the last surface of the table |  | 39.612 | mm | 0.158 | printed | the lens table of Example 8 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004189212_Example08_Tale46.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- The text prints the radius of surface 11 with the other sign. With the sign used here, which is
  that of the Zemax file, the printed focal length follows.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
