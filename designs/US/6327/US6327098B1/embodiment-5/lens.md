# Zoom lens, 11 elements, 20.6 mm, f/4

- lens: US6327098B1/embodiment-5
- source: US6327098B1
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.6
- f_number: 4
- half_field_deg: 47.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle zoom lens system". It
has 11 elements and 2 aspheric surfaces. The focal length is 20.6 mm at f/4, with a half field of
47.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.9 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 17.929 | 7.3 | air |  |
| 3 | 71.7 | 1.5 | 1.804 / 46.6 | element 2 |
| 4 | 24.6 | 0.28 | 1.53256 / 45.9 | element 3 |
| 5 | 19.581 | 8.93 | air | asphere |
| 6 | 37.35 | 3.05 | 1.84666 / 23.8 | element 4 |
| 7 | 84.318 | 14.651 | air |  |
| 8 | 56.405 | 5 | 1.51742 / 52.4 | element 5 |
| 9 | -23.707 | 1.5 | 1.804 / 46.6 | element 6 |
| 10 | -59.155 | 8.485 | air |  |
| 11 | infinity | 1.7 | air | stop |
| 12 | infinity | 2.73 | 1.61772 / 49.8 | element 7 |
| 13 | -33.209 | 0.1 | air |  |
| 14 | 24.406 | 5.4 | 1.48749 / 70.2 | element 8 |
| 15 | -24.406 | 1.5 | 1.8061 / 40.9 | element 9 |
| 16 | 135 | 8.38 | air |  |
| 17 | 46.238 | 2.08 | 1.84666 / 23.8 | element 10 |
| 18 | 21.5 | 1.73 | air |  |
| 19 | -139 | 3 | 1.58913 / 61.2 | element 11 |
| 20 | -22.003 | 36.91 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | -9.67E-06 | -1.87E-08 | -8.47E-11 |
| 20 | 0 | 2.53E-06 | -6.23E-09 | -2.97E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.6 | mm | 0.0824 | printed | the lens table of Embodiment 5 |
| bf | paraxial focus from the last surface of the table |  | 36.91 | mm | 0.148 | printed | the lens table of Embodiment 5 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US006327098_Example05P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `f` (calculated 20.7031). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
