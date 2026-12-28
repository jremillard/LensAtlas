# Zoom lens, 17 elements, 72 to 290 mm, f/4.16 to 5.83

- lens: US20170003486A1/example-5
- source: US20170003486A1
- example: Example 5 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 290
- f_number: 4.16 to 5.83
- half_field_deg: 16.72 to 4.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens from the patent "ZOOM LENS AND IMAGE PICKUP APPARATUS INCLUDING THE SAME". It has 17
elements with spherical surfaces only. The focal length is 72 to 290 mm at f/4.16 to 5.83, with a
half field of 16.72 to 4.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72 | 4.16 | 16.72 | 1.99 | 29.22 | 37.95 | 11.85 | 9.52 |
| 2 | 144 | 5.06 | 8.54 | 41.81 | 17.55 | 25.64 | 5.73 | 39.63 |
| 3 | 290 | 5.83 | 4.27 | 71.99 | 2.44 | 22.47 | 2.42 | 61.21 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.686 | 5.15 | 1.48749 / 70.2 | element 1 |
| 2 | infinity | 0.15 | air |  |
| 3 | 117.701 | 2.1 | 1.834 / 37.2 | element 2 |
| 4 | 64.332 | 7 | 1.497 / 81.5 | element 3 |
| 5 | 740.701 | d5 | air |  |
| 6 | -866.644 | 4.65 | 1.53172 / 48.8 | element 4 |
| 7 | -43.671 | 1.65 | 1.51823 / 58.9 | element 5 |
| 8 | -349.361 | 4.88 | air |  |
| 9 | -163.831 | 1.1 | 1.7725 / 49.6 | element 6 |
| 10 | 26.373 | 3.2 | 1.85478 / 24.8 | element 7 |
| 11 | 70.182 | 2.33 | air |  |
| 12 | -59.794 | 1.05 | 1.7725 / 49.6 | element 8 |
| 13 | 497.341 | d13 | air |  |
| 14 | infinity | 0.98 | air | stop |
| 15 | 85.803 | 3.25 | 1.66672 / 48.3 | element 9 |
| 16 | -85.803 | 0.15 | air |  |
| 17 | 55.992 | 4.65 | 1.48749 / 70.2 | element 10 |
| 18 | -55.992 | 1.25 | 2.001 / 29.1 | element 11 |
| 19 | -496.53 | d19 | air |  |
| 20 | 111.592 | 1.3 | 2.001 / 29.1 | element 12 |
| 21 | 46.446 | 1.28 | air |  |
| 22 | 122.313 | 3.9 | 1.48749 / 70.2 | element 13 |
| 23 | -63.603 | 0.15 | air |  |
| 24 | 40.018 | 4.1 | 1.6779 / 55.3 | element 14 |
| 25 | -682.473 | d25 | air |  |
| 26 | -129.824 | 2.5 | 1.80809 / 22.8 | element 15 |
| 27 | -52.519 | 1.15 | 1.51742 / 52.4 | element 16 |
| 28 | 39.368 | d28 | air |  |
| 29 | -54.446 | 1.55 | 1.48749 / 70.2 | element 17 |
| 30 | -109.719 | 38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | the lens table of Example 5 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38 | mm | 0.152 | printed | the lens table of Example 5 |
| f_2 | focal length | position 2 | 144 | mm | 0.576 | printed | the lens table of Example 5 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38 | mm | 0.152 | printed | the lens table of Example 5 |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | the lens table of Example 5 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38 | mm | 0.152 | printed | the lens table of Example 5 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20170003486_Example05P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- The last thickness is the sum of two printed spaces, 0.2 to a plane surface and 37.8 from there.
