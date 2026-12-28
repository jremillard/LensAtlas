# Zoom lens, 14 elements, 72.1 to 292.1 mm, f/4.71 to 6.49

- lens: US20210026133A1/example-4
- source: US20210026133A1
- example: Example 4 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 292.1
- f_number: 4.71 to 6.49
- half_field_deg: 11.67 to 2.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens from the patent "OPTICAL SYSTEM, OPTICAL APPARATUS, AND METHOD OF MANUFACTURING OPTICAL
SYSTEM". It has 14 elements with spherical surfaces only. The focal length is 72.1 to 292.1 mm at
f/4.71 to 6.49, with a half field of 11.67 to 2.84 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.707 | 11.6705 | 2.306 | 32.727 | 10.112 | 43.294 |
| 2 | 135 | 4.863 | 6.109 | 36.768 | 21.603 | 13.56 | 45.652 |
| 3 | 292.1 | 6.494 | 2.842 | 51.599 | 2.157 | 16.367 | 70.374 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.841 | 5.6 | 1.5168 / 63.88 | element 1 |
| 2 | -447.915 | 0.2 | air |  |
| 3 | 112.303 | 1.7 | 1.61155 / 31.26 | element 2 |
| 4 | 39.024 | 8 | 1.51742 / 52.2 | element 3 |
| 5 | 262.5 | d5 | air |  |
| 6 | -239.035 | 1.3 | 1.6968 / 55.52 | element 4 |
| 7 | 20.159 | 4 | 1.80809 / 22.74 | element 5 |
| 8 | 61.046 | 2.038 | air |  |
| 9 | -54.537 | 1.4 | 1.85026 / 32.35 | element 6 |
| 10 | 167.455 | d10 | air |  |
| 11 | 102.636 | 3.4 | 1.58913 / 61.22 | element 7 |
| 12 | -68.899 | d12 | air |  |
| 13 | 39.218 | 5.5 | 1.497 / 81.73 | element 8 |
| 14 | -39.212 | 1.3 | 1.85026 / 32.35 | element 9 |
| 15 | 207.543 | 0.2 | air |  |
| 16 | 51.63 | 3.7 | 1.48749 / 70.31 | element 10 |
| 17 | -98.216 | 0.9 | air |  |
| 18 | infinity | 23.297 | air | stop |
| 19 | -79.941 | 3.3 | 1.801 / 34.92 | element 11 |
| 20 | -17.991 | 1 | 1.7 / 48.11 | element 12 |
| 21 | 29.977 | 2 | air |  |
| 22 | 35.573 | 3.5 | 1.60342 / 38.03 | element 13 |
| 23 | -52.781 | 6.6996 | air |  |
| 24 | -20.538 | 1.2 | 1.7725 / 49.62 | element 14 |
| 25 | -34.657 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | the lens table of Example 4 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.294 | mm | 0.173 | printed | the lens table of Example 4 |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | the lens table of Example 4 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.652 | mm | 0.183 | printed | the lens table of Example 4 |
| f_3 | focal length | position 3 | 292.1 | mm | 1.17 | printed | the lens table of Example 4 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.374 | mm | 0.281 | printed | the lens table of Example 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20210026133_Example04P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
