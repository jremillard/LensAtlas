# Zoom lens, 13 elements, 56.6 to 194 mm, f/4.12 to 5.77

- lens: US20060245079A1/example-5
- source: US20060245079A1
- example: Example 5 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.6 to 194
- f_number: 4.12 to 5.77
- half_field_deg: 14.45 to 4.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens from the patent "Zoom lens system". It has 13 elements with spherical surfaces only. The
focal length is 56.6 to 194 mm at f/4.12 to 5.77, with a half field of 14.45 to 4.16 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d23 |
|---|---|---|---|---|---|---|
| 1 | 56.6 | 4.12 | 14.45 | 3.6 | 18 | 41.04 |
| 2 | 134.9 | 5.06 | 5.79 | 33 | 7.1 | 49.6 |
| 3 | 194 | 5.77 | 4.16 | 38.3 | 1.5 | 58.88 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141 | 1.8 | 1.834 / 37.2 | element 1 |
| 2 | 53.01 | 6.5 | 1.4978 / 82.6 | element 2 |
| 3 | -86.08 | 0.1 | air |  |
| 4 | 42.91 | 2.7 | 1.5168 / 64.1 | element 3 |
| 5 | 75.73 | d5 | air |  |
| 6 | -162.22 | 3 | 1.8467 / 23.8 | element 4 |
| 7 | -25.3 | 1 | 1.6516 / 58.5 | element 5 |
| 8 | 42.35 | 3 | air |  |
| 9 | -26.08 | 1 | 1.7725 / 49.6 | element 6 |
| 10 | 946.2 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 111.82 | 3 | 1.4978 / 82.6 | element 7 |
| 13 | -53.55 | 0.1 | air |  |
| 14 | 38.45 | 5.7 | 1.603 / 65.5 | element 8 |
| 15 | -25.72 | 1.3 | 1.8038 / 33.9 | element 9 |
| 16 | 82.45 | 0.1 | air |  |
| 17 | 25.08 | 4 | 1.618 / 63.4 | element 10 |
| 18 | 438.55 | 16.5 | air |  |
| 19 | 27.83 | 1 | 1.8348 / 42.7 | element 11 |
| 20 | 12.93 | 4.5 | 1.62 / 36.2 | element 12 |
| 21 | -42.56 | 2.5 | air |  |
| 22 | -18.17 | 1 | 1.788 / 47.4 | element 13 |
| 23 | 394.32 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.6 | mm | 0.226 | printed | the lens table of Example 5 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.04 | mm | 0.164 | printed | the lens table of Example 5 |
| f_2 | focal length | position 2 | 134.9 | mm | 0.54 | printed | the lens table of Example 5 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.6 | mm | 0.198 | printed | the lens table of Example 5 |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | the lens table of Example 5 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 58.88 | mm | 0.236 | printed | the lens table of Example 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20060245079_Example05P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to these angles.
- Aperture: the plots of the patent are labelled with these F-numbers.
