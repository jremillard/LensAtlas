# Zoom lens, 14 elements, 45.02 mm, f/4.5

- lens: US6128140A/embodiment-4
- source: US6128140A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45.02
- f_number: 4.5
- half_field_deg: 25.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 14
elements and 2 aspheric surfaces. The focal length is 45.02 mm at f/4.5, with a half field of 25.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 445.92 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 81.224 | 5.75 | 1.7725 / 49.6 | element 2 |
| 3 | -2385.674 | 0.1 | air |  |
| 4 | 47.974 | 4.73 | 1.7725 / 49.6 | element 3 |
| 5 | 128.252 | 12.2 | air |  |
| 6 | 159.75 | 0.3 | 1.5263 / 51.1 | element 4, asphere |
| 7 | 102 | 1.3 | 1.83481 / 42.7 | element 5 |
| 8 | 14.372 | 5.73 | air |  |
| 9 | -40.949 | 4.85 | 1.51742 / 52.4 | element 6 |
| 10 | -16.57 | 1.2 | 1.83481 / 42.7 | element 7 |
| 11 | -234 | 0.11 | air |  |
| 12 | 52.969 | 4.23 | 1.84666 / 23.8 | element 8 |
| 13 | -26.25 | 0.23 | air |  |
| 14 | -23.44 | 1.2 | 1.804 / 46.6 | element 9 |
| 15 | -354.6 | 6.58 | air |  |
| 16 | infinity | 1.2 | air | stop |
| 17 | 37.78 | 4.52 | 1.618 / 63.4 | element 10 |
| 18 | -46.694 | 0.1 | air |  |
| 19 | 21.73 | 4.4 | 1.48749 / 70.2 | element 11 |
| 20 | 600 | 2.5 | air |  |
| 21 | -38.754 | 1.2 | 1.84666 / 23.8 | element 12 |
| 22 | 90.467 | 4.02 | air |  |
| 23 | 42.227 | 5 | 1.60311 / 60.7 | element 13 |
| 24 | -24.14 | 0.1 | air |  |
| 25 | -376.147 | 2 | 1.75041 / 45.4 | element 14, asphere |
| 26 | 35 | 55.08 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -1 | 1.909E-05 | -4.356E-08 | 1E-10 |
| 25 | -1 | -4.099E-05 | -5.54E-08 | -3.626E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45.02 | mm | 0.18 | printed | the lens table of Embodiment 4 |
| bf | paraxial focus from the last surface of the table |  | 55.08 | mm | 0.22 | printed | the lens table of Embodiment 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US006128140_Example04P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 45.128. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 56.4388). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
