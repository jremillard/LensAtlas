# Zoom lens, 15 elements, 14.4 to 23.8 mm, f/2.88

- lens: US7359125B2/example-1
- source: US7359125B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 23.8
- f_number: 2.88
- half_field_deg: 57.35 to 41.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Two-lens-group zoom lens system". It has 15
elements and 3 aspheric surfaces. The focal length is 14.4 to 23.8 mm at f/2.88, with a half field
of 57.35 to 41.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d11 | d27 |
|---|---|---|---|---|---|
| 1 | 14.4 | 2.88 | 57.35 | 31.93 | 38.7 |
| 2 | 18 | 2.88 | 50.29 | 16.37 | 44.55 |
| 3 | 23.8 | 2.88 | 41.9 | 1.2 | 53.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.3937 | 3.5 | 1.804 / 46.58 | element 1 |
| 2 | 32.2703 | 7.0835 | air |  |
| 3 | 35.5 | 4 | 1.6779 / 55.34 | element 2 |
| 4 | 19.5117 | 12.8951 | air | asphere |
| 5 | 87.0449 | 2.5 | 1.741 / 52.67 | element 3 |
| 6 | 26.3306 | 0.3 | 1.55389 / 38.09 | element 4 |
| 7 | 30.2448 | 12.6887 | air | asphere |
| 8 | -67.993 | 2.5896 | 1.49782 / 82.52 | element 5 |
| 9 | 48.0626 | 2 | air |  |
| 10 | 48.488 | 5.9634 | 1.8044 / 39.59 | element 6 |
| 11 | -181.2948 | d11 | air |  |
| 12 | 34.6184 | 1 | 1.83481 / 42.72 | element 7 |
| 13 | 19.4637 | 5.2931 | 1.62374 / 47.04 | element 8 |
| 14 | 611.599 | 5.86 | air |  |
| 15 | infinity | 1.6689 | air | stop |
| 16 | -265.5383 | 2.6545 | 1.5168 / 64.1 | element 9 |
| 17 | -47.2569 | 9.0744 | air |  |
| 18 | -27.9322 | 1.6819 | 1.83481 / 42.72 | element 10 |
| 19 | 138.6775 | 0.1 | air |  |
| 20 | 35.6745 | 4.4701 | 1.57099 / 50.8 | element 11 |
| 21 | -71.8719 | 0.1 | air |  |
| 22 | 27.2079 | 1.3817 | 1.772789 / 49.45 | element 12 |
| 23 | 16.4317 | 8.491 | 1.49782 / 82.52 | element 13 |
| 24 | -53 | 1.721 | air |  |
| 25 | 1336.7107 | 1 | 1.8061 / 40.94 | element 14 |
| 26 | 20.3824 | 6.3537 | 1.58913 / 61.18 | element 15 |
| 27 | -60.1135 | d27 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -0.9087 | -5.1181E-07 | 7.1056E-10 | -1.9817E-11 | 1.9226E-14 | -6.0945E-18 | 0 |
| 7 | -7.3795 | 4.2239E-05 | -7.8972E-08 | 2.9788E-10 | -5.9331E-13 | 6.0285E-16 | -7.4037E-20 |
| 27 | 5.0164 | 1.9855E-05 | 6.9569E-09 | 1.5384E-10 | -5.8393E-13 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.7 | mm | 0.155 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.55 | mm | 0.178 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 23.8 | mm | 0.0952 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.97 | mm | 0.216 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US007359125_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to these angles.
