# Zoom lens, 8 elements, 55 mm, f/4.7

- lens: US6078435A/embodiment-2
- source: US6078435A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 55
- f_number: 4.7
- half_field_deg: 21.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 55 mm at f/4.7, with a half field of 21.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 8. The lens table prints only the whole space. The Zemax file has the
  stop 9.73 behind surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.732 | 3.52 | 1.57501 / 41.5 | element 1 |
| 2 | 6072.068 | 0.1 | air |  |
| 3 | 74.525 | 1.8 | 1.8061 / 40.9 | element 2 |
| 4 | 19.698 | 7.14 | air |  |
| 5 | -1323.476 | 1.6 | 1.51633 / 64.1 | element 3 |
| 6 | 34.825 | 3.31 | air |  |
| 7 | 29.618 | 3.44 | 1.78472 / 25.7 | element 4 |
| 8 | 62.443 | 10.8 | air |  |
| 9 | 38.665 | 3.5 | 1.62299 / 58.2 | element 5 |
| 10 | -84.099 | 0.1 | air |  |
| 11 | 19.266 | 4 | 1.53172 / 48.9 | element 6 |
| 12 | 130.704 | 0.65 | air |  |
| 13 | -116.615 | 7 | 1.71736 / 29.5 | element 7 |
| 14 | 17.282 | 3.8 | air |  |
| 15 | 154.509 | 3.5 | 1.51633 / 64.1 | element 8 |
| 16 | -29.124 | 70.06 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 55 | mm | 0.22 | printed | the lens table of Embodiment 2 |
| bf | paraxial focus from the last surface of the table |  | 70.06 | mm | 0.28 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US006078435_Example02P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
