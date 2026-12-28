# Zoom lens, 12 elements, 103.01 to 290 mm, f/4.6 to 5.7

- lens: US5347399A/example-7
- source: US5347399A
- example: Example 7 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103.01 to 290
- f_number: 4.6 to 5.7
- half_field_deg: 11.9 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 103.01 to 290 mm at f/4.6 to 5.7, with a
half field of 11.9 to 4.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 17. The lens table prints only the whole space. The Zemax file has the
  stop 14.7 behind surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d22 |
|---|---|---|---|---|---|---|
| 1 | 103.01 | 4.6 | 11.9 | 2.3 | 42.45 | 47 |
| 2 | 180 | 4.9 | 6.7 | 18.09 | 22.11 | 51.56 |
| 3 | 290 | 5.7 | 4.2 | 24.1 | 1.5 | 66.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.942 | 5.75 | 1.56907 / 71.3 | element 1 |
| 2 | -2238.318 | 0.2 | air |  |
| 3 | 95.49 | 10.31 | 1.43875 / 95 | element 2 |
| 4 | -102.72 | 0.98 | air |  |
| 5 | -102.802 | 2.4 | 1.84666 / 23.9 | element 3 |
| 6 | -207.668 | d6 | air |  |
| 7 | 453 | 5.1 | 1.80518 / 25.4 | element 4 |
| 8 | -44.85 | 1.5 | 1.6968 / 55.5 | element 5 |
| 9 | 51.555 | 4.5 | air |  |
| 10 | -48.28 | 1.5 | 1.7725 / 49.6 | element 6 |
| 11 | 237.774 | d11 | air |  |
| 12 | 97.945 | 3.9 | 1.6485 / 53 | element 7 |
| 13 | -112.953 | 0.2 | air |  |
| 14 | 39.443 | 7.33 | 1.497 / 81.6 | element 8 |
| 15 | -90.719 | 0.09 | air |  |
| 16 | -91.054 | 1.5 | 1.84666 / 23.9 | element 9 |
| 17 | 374.714 | 49.03 | air |  |
| 18 | 47.73 | 3.17 | 1.51742 / 52.4 | element 10 |
| 19 | -2275 | 1.8 | air |  |
| 20 | -34.106 | 1.5 | 1.8061 / 40.9 | element 11 |
| 21 | 34.106 | 4.74 | 1.78472 / 25.7 | element 12 |
| 22 | -211.464 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.01 | mm | 0.412 | printed | the lens table of Example 7 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 47 | mm | 0.188 | printed | the lens table of Example 7 |
| f_2 | focal length | position 2 | 180 | mm | 0.72 | printed | the lens table of Example 7 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.56 | mm | 0.206 | printed | the lens table of Example 7 |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | the lens table of Example 7 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66.15 | mm | 0.265 | printed | the lens table of Example 7 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005347399_Example07P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
