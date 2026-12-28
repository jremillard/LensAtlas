# Zoom lens, 11 elements, 28.85 mm, f/4.5

- lens: US3771853A/embodiment-3
- source: US3771853A
- example: Embodiment 3, page 11 of the PDF
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.85
- f_number: 4.5
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "FOUR COMPONENT ZOOM LENS". It has 11 elements
with spherical surfaces only. The focal length is 28.85 mm at f/4.5, with a half field of 37
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 10. The lens table prints only the whole space. The Zemax file has the
  stop 4 behind surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.201 | 2 | 1.52 / 70.1 | element 1 |
| 2 | 28.743 | 11.5 | air |  |
| 3 | -744.562 | 4.2 | 1.80411 / 46.4 | element 2 |
| 4 | -70.591 | 1.3 | 1.44628 / 67.2 | element 3 |
| 5 | 29.871 | 30.3905 | air |  |
| 6 | 39.507 | 4.5 | 1.61117 / 55.8 | element 4 |
| 7 | -32.141 | 1.1 | 1.8411 / 43.3 | element 5 |
| 8 | -65.335 | 0.1 | air |  |
| 9 | 18.809 | 3 | 1.54072 / 47.2 | element 6 |
| 10 | 60.333 | 4.8 | air |  |
| 11 | -117.506 | 1.7 | 1.6968 / 55.6 | element 7 |
| 12 | -19.07 | 1 | 1.80454 / 39.5 | element 8 |
| 13 | 19.373 | 1.0864 | air |  |
| 14 | 889.704 | 0.7 | 1.72825 / 28.3 | element 9 |
| 15 | 22.348 | 2.4 | 1.8411 / 43.3 | element 10 |
| 16 | -53.729 | 0.5 | air |  |
| 17 | -55 | 4.8 | 1.76684 / 46.6 | element 11 |
| 18 | -24.222 | 37.768 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.85 | mm | 0.115 | printed | the lens table of Embodiment 3 |
| bf | paraxial focus from the last surface of the table |  | 37.768 | mm | 0.151 | printed | the lens table of Embodiment 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 11 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003771853_Example03_Tale15.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
