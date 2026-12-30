# Fisheye projection lens with an image inside, 23 elements, 9 mm, f/2.5001 to 2.5

- lens: US10816780B2/example-3
- source: US10816780B2
- example: Example 3, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 9
- f_number: 2.5001 to 2.5
- half_field_deg: 91.6
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye projection lens with an image inside by Panasonic from the patent "Lens system, and image
projection apparatus and imaging apparatus that include the same". It has 23 elements with spherical
surfaces only. The focal length is 9 mm at f/2.5001 to 2.5, with a half field of 91.6 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 35.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d14 | d18 | d49 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.50006 | 91.6 | 1.9971 | 6.4388 | 9.35277 | 4000 |
| 2 | 9 | 2.50013 | 91.6 | 2 | 6.436 | 9.37268 | 2000 |
| 3 | 9 | 2.50004 | 91.6 | 1.9959 | 6.44 | 9.34417 | 7000 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.4869 | 3.5 | 1.90366 / 31.3 |  |
| 2 | 32.8412 | 8.2423 | air |  |
| 3 | 60.6382 | 2.5 | 1.83481 / 42.7 |  |
| 4 | 20.5188 | 10.6419 | air |  |
| 5 | -361.5415 | 2 | 1.51823 / 59.0 |  |
| 6 | 20.2313 | 3.1096 | air |  |
| 7 | 23.9826 | 10.839 | 1.48749 / 70.4 |  |
| 8 | -67.2699 | 7.6708 | air |  |
| 9 | -64.8182 | 15 | 1.72916 / 54.6 |  |
| 10 | -14.7717 | 0.2 | air |  |
| 11 | -15.2363 | 2 | 1.80809 / 22.8 |  |
| 12 | 151.8984 | 2.3136 | air |  |
| 13 | 305.7349 | 7.3338 | 1.59349 / 67.0 |  |
| 14 | -26.7515 | d14 | air |  |
| 15 | 80.1029 | 13.6766 | 1.48749 / 70.4 |  |
| 16 | -50.4608 | 14.3049 | air |  |
| 17 | -35.9342 | 3 | 1.64769 / 33.8 |  |
| 18 | 152.4302 | d18 | air |  |
| 19 | -195.0379 | 10.4123 | 1.80809 / 22.8 |  |
| 20 | -44.4146 | 0.2 | air |  |
| 21 | 182.2707 | 8.3401 | 1.80518 / 25.5 |  |
| 22 | -137.0959 | 0.2 | air |  |
| 23 | 51.8742 | 9.5509 | 1.80809 / 22.8 |  |
| 24 | 113.6702 | 31.1807 | air |  |
| 25 | -150.1663 | 6.2218 | 1.48749 / 70.4 |  |
| 26 | -40.9249 | 0.7259 | air |  |
| 27 | -43.4197 | 2 | 1.72825 / 28.3 |  |
| 28 | 44.6563 | 72.0733 | air |  |
| 29 | -1070.172 | 8.8062 | 1.72916 / 54.6 |  |
| 30 | -79.8736 | 87.6792 | air |  |
| 31 | 165.9518 | 2 | 1.59349 / 67.0 |  |
| 32 | 80.3341 | 13.6991 | air |  |
| 33 | 124.9285 | 4.7325 | 1.84666 / 23.8 |  |
| 34 | -704.2702 | 45.6947 | air |  |
| 35 | infinity | 65.0288 | air | stop |
| 36 | 128.1733 | 2 | 1.8061 / 33.3 |  |
| 37 | 63.7675 | 5.0563 | air |  |
| 38 | 96.2671 | 8.4905 | 1.55032 / 75.5 |  |
| 39 | -64.1496 | 0.2185 | air |  |
| 40 | -80.0573 | 2 | 1.80518 / 25.5 |  |
| 41 | 90.7356 | 0.6659 | air |  |
| 42 | 97.7586 | 9.7567 | 1.55032 / 75.5 |  |
| 43 | -55.6092 | 2.0176 | air |  |
| 44 | -54.9295 | 2.5 | 1.80518 / 25.5 |  |
| 45 | -101.9236 | 2.8224 | air |  |
| 46 | 83.9699 | 6.8375 | 1.72916 / 54.6 |  |
| 47 | -468.9113 | 10 | air |  |
| 48 | infinity | 95 | 1.5168 / 64.2 | plane plate |
| 49 | infinity | d49 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | Table 7 |
| f_2 | focal length | position 2 | 9 | mm | 0.036 | printed | Table 7 |
| f_3 | focal length | position 3 | 9 | mm | 0.036 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. The patent
  prints focal length and F-number with a minus sign. The signs are dropped here.
- The picture is thrown on a dome. The screen is a sphere with the radius 4200, 2100 or 7350 mm for
  the three distances. The distance is counted along the axis.
- The printed height of the picture on the display is 14.406 mm.
- The space behind the stop (surface 35) is printed as 5.0288. The sum of the spaces is then 60.000
  short of the printed total length of 640.0321 at each distance, and the focal length is 7.77 in
  place of 9.0. With 65.0288 total length, focal length and image place all agree and the picture is
  sharp, so a digit is wrong; the corrected value is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
