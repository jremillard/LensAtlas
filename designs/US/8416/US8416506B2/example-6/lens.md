# Zoom lens, 21 elements, 71.4 to 196 mm, f/2.89

- lens: US8416506B2/example-6
- source: US8416506B2
- example: Example 6 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 196
- f_number: 2.89
- half_field_deg: 16.96 to 6.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus equipped therewith
and method for manufacturing the zoom lens". It has 21 elements with spherical surfaces only. The
focal length is 71.4 to 196 mm at f/2.89, with a half field of 16.96 to 6.12 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 27, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d20 | d22 | d38 |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 2.89 | 16.96 | 2.054 | 25.896 | 5.289 | 19.899 | 53.787 |
| 2 | 135 | 2.89 | 8.9 | 23.103 | 13.196 | 12.53 | 4.308 | 53.787 |
| 3 | 196 | 2.89 | 6.12 | 30.776 | 2.011 | 16.871 | 3.48 | 53.787 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 381.302 | 2.5 | 1.795041 / 28.69 | element 1 |
| 2 | 106.425 | 8.8 | 1.49782 / 82.52 | element 2 |
| 3 | -1149.1256 | 0.1 | air |  |
| 4 | 98.2127 | 8.5 | 1.49782 / 82.52 | element 3 |
| 5 | -1919.418 | 0.1 | air |  |
| 6 | 66.6347 | 8.5 | 1.49782 / 82.52 | element 4 |
| 7 | 293.0617 | d7 | air |  |
| 8 | 228.7827 | 2.1 | 1.816 / 46.62 | element 5 |
| 9 | 33.2041 | 10 | air |  |
| 10 | -117.4258 | 2.1 | 1.48749 / 70.41 | element 6 |
| 11 | 37.996 | 6.2 | 1.84666 / 23.78 | element 7 |
| 12 | 287.5696 | 4.2 | air |  |
| 13 | -53.8038 | 3.3 | 1.805181 / 25.43 | element 8 |
| 14 | -38.973 | 2.1 | 1.816 / 46.62 | element 9 |
| 15 | -2687.3318 | d15 | air |  |
| 16 | -1365.0388 | 3.8 | 1.743997 / 44.78 | element 10 |
| 17 | -93.5331 | 0.1 | air |  |
| 18 | 77.7004 | 2.4 | 1.84666 / 23.78 | element 11 |
| 19 | 47.761 | 8.8 | 1.603001 / 65.46 | element 12 |
| 20 | -130.8829 | d20 | air |  |
| 21 | -90.0052 | 2.5 | 1.84666 / 23.78 | element 13 |
| 22 | -222.5672 | d22 | air |  |
| 23 | 156.581 | 3.8 | 1.49782 / 82.52 | element 14 |
| 24 | -223.4996 | 0.1 | air |  |
| 25 | 48.3764 | 4 | 1.49782 / 82.52 | element 15 |
| 26 | 104.4479 | 6.6 | air |  |
| 27 | infinity | 15.4 | air | stop |
| 28 | 629.9782 | 3.8 | 1.72825 / 28.46 | element 16 |
| 29 | -55.448 | 1.6 | 1.57957 / 53.71 | element 17 |
| 30 | 55.4345 | 4 | air |  |
| 31 | 482.0258 | 1.6 | 1.8044 / 39.57 | element 18 |
| 32 | 58.8315 | 4 | air |  |
| 33 | 182.5454 | 5 | 1.49782 / 82.52 | element 19 |
| 34 | -61.2108 | 0.1 | air |  |
| 35 | 40.0944 | 6.5 | 1.49782 / 82.52 | element 20 |
| 36 | -880.4337 | 4.75 | air |  |
| 37 | -53.2131 | 2 | 1.85026 / 32.35 | element 21 |
| 38 | -148.8412 | d38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | the lens table of Example 6 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 53.787 | mm | 0.215 | printed | the lens table of Example 6 |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | the lens table of Example 6 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.787 | mm | 0.215 | printed | the lens table of Example 6 |
| f_3 | focal length | position 3 | 196 | mm | 0.784 | printed | the lens table of Example 6 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.787 | mm | 0.215 | printed | the lens table of Example 6 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US008416506_Example06P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
