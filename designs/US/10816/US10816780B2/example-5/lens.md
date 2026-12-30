# Fisheye projection lens with an image inside, 23 elements, 8.65 mm, f/2.5 to 2.5

- lens: US10816780B2/example-5
- source: US10816780B2
- example: Example 5, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 8.65
- f_number: 2.5 to 2.5
- half_field_deg: 102
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye projection lens with an image inside by Panasonic from the patent "Lens system, and image
projection apparatus and imaging apparatus that include the same". It has 23 elements with spherical
surfaces only. The focal length is 8.65 mm at f/2.5 to 2.5, with a half field of 102 degrees. The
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
| 1 | 8.65 | 2.50004 | 102 | 5.5372 | 7.381 | 9.23513 | 4000 |
| 2 | 8.65 | 2.50011 | 102 | 5.5531 | 7.3651 | 9.2535 | 2000 |
| 3 | 8.65 | 2.50002 | 102 | 5.5399 | 7.3783 | 9.22719 | 7000 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.7062 | 3.5 | 1.90366 / 31.3 |  |
| 2 | 33.7378 | 9.6034 | air |  |
| 3 | 52.2947 | 2.5 | 1.83481 / 42.7 |  |
| 4 | 21.8876 | 10.22 | air |  |
| 5 | 243.4931 | 2 | 1.62041 / 60.3 |  |
| 6 | 18.9943 | 4.4709 | air |  |
| 7 | 24.6612 | 11.3876 | 1.48749 / 70.4 |  |
| 8 | -66.7739 | 3.8696 | air |  |
| 9 | -55.2096 | 15 | 1.72916 / 54.6 |  |
| 10 | -14.4201 | 0.2 | air |  |
| 11 | -14.9029 | 2 | 1.80809 / 22.8 |  |
| 12 | 164.2293 | 2.4327 | air |  |
| 13 | -510.0038 | 7.8762 | 1.59349 / 67.0 |  |
| 14 | -24.3173 | d14 | air |  |
| 15 | 65.3714 | 13.6134 | 1.48749 / 70.4 |  |
| 16 | -56.3912 | 12.8749 | air |  |
| 17 | -44.6612 | 3 | 1.64769 / 33.8 |  |
| 18 | 99.3668 | d18 | air |  |
| 19 | -856.7907 | 12.1784 | 1.80809 / 22.8 |  |
| 20 | -55.4672 | 0.2 | air |  |
| 21 | 343.6918 | 9.3937 | 1.80518 / 25.5 |  |
| 22 | -119.8962 | 0.2 | air |  |
| 23 | 52.9805 | 14.4854 | 1.80809 / 22.8 |  |
| 24 | 87.9351 | 35.6302 | air |  |
| 25 | -395.0787 | 7.2075 | 1.48749 / 70.4 |  |
| 26 | -43.9387 | 1.5136 | air |  |
| 27 | -42.7977 | 2 | 1.72825 / 28.3 |  |
| 28 | 46.8564 | 72.4753 | air |  |
| 29 | -771.1134 | 8.6281 | 1.72916 / 54.6 |  |
| 30 | -77.6615 | 95.5766 | air |  |
| 31 | 161.1551 | 4.9172 | 1.84666 / 23.8 |  |
| 32 | -240.6117 | 1.2698 | air |  |
| 33 | -143.9505 | 2 | 1.59349 / 67.0 |  |
| 34 | 1171.8634 | 41.6089 | air |  |
| 35 | infinity | 60.2999 | air | stop |
| 36 | 165.0868 | 2 | 1.8061 / 33.3 |  |
| 37 | 66.6496 | 4.1223 | air |  |
| 38 | 150.8431 | 8.8197 | 1.55032 / 75.5 |  |
| 39 | -47.5194 | 0.7129 | air |  |
| 40 | -49.8207 | 2 | 1.80518 / 25.5 |  |
| 41 | 239.6285 | 0.2 | air |  |
| 42 | 118.6456 | 10.8968 | 1.55032 / 75.5 |  |
| 43 | -47.8969 | 0.7987 | air |  |
| 44 | -46.0148 | 2.5 | 1.80518 / 25.5 |  |
| 45 | -68.9021 | 0.2 | air |  |
| 46 | 84.3392 | 6.498 | 1.72916 / 54.6 |  |
| 47 | -1209.1925 | 10 | air |  |
| 48 | infinity | 95 | 1.5168 / 64.2 | plane plate |
| 49 | infinity | d49 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.65 | mm | 0.0346 | printed | Table 13 |
| f_2 | focal length | position 2 | 8.65 | mm | 0.0346 | printed | Table 13 |
| f_3 | focal length | position 3 | 8.65 | mm | 0.0346 | printed | Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. The patent
  prints focal length and F-number with a minus sign. The signs are dropped here.
- The picture is thrown on a dome. The screen is a sphere with the radius 5200, 2600 or 9100 mm for
  the three distances. The distance is counted along the axis.
- The printed height of the picture on the display is 15.3432 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
