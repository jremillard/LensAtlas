# Fisheye projection lens with an image inside, 23 elements, 9 mm, f/2.5 to 2.5

- lens: US10816780B2/example-4
- source: US10816780B2
- example: Example 4, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 9
- f_number: 2.5 to 2.5
- half_field_deg: 91.6
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye projection lens with an image inside by Panasonic from the patent "Lens system, and image
projection apparatus and imaging apparatus that include the same". It has 23 elements with spherical
surfaces only. The focal length is 9 mm at f/2.5 to 2.5, with a half field of 91.6 degrees. The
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
| 1 | 9 | 2.50002 | 91.6 | 1.9947 | 6.2449 | 9.39214 | 4000 |
| 2 | 9 | 2.50008 | 91.6 | 2 | 6.2396 | 9.41206 | 2000 |
| 3 | 9 | 2.49999 | 91.6 | 1.9927 | 6.2468 | 9.38354 | 7000 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.6507 | 3.5 | 1.8042 / 46.5 |  |
| 2 | 32.0063 | 7.6599 | air |  |
| 3 | 58.1177 | 2.5 | 1.8042 / 46.5 |  |
| 4 | 20.043 | 9.9798 | air |  |
| 5 | -16711.8443 | 2 | 1.52499 / 66.7 |  |
| 6 | 18.5566 | 3.0071 | air |  |
| 7 | 21.2618 | 11.4964 | 1.49199 / 69.9 |  |
| 8 | -75.5392 | 7.5646 | air |  |
| 9 | -72.5633 | 15 | 1.72766 / 54.7 |  |
| 10 | -14.0996 | 0.5892 | air |  |
| 11 | -14.0515 | 2 | 1.8246 / 24.4 |  |
| 12 | 283.2155 | 1.5383 | air |  |
| 13 | 311.8789 | 7.6969 | 1.59427 / 61.8 |  |
| 14 | -26.569 | d14 | air |  |
| 15 | 75.4949 | 9.71 | 1.487 / 70.4 |  |
| 16 | -52.2881 | 17.4884 | air |  |
| 17 | -34.4224 | 3 | 1.66488 / 31.5 |  |
| 18 | 155.6223 | d18 | air |  |
| 19 | -233.6455 | 10.276 | 1.8467 / 23.8 |  |
| 20 | -48.5553 | 0.2 | air |  |
| 21 | 204.3209 | 8.9412 | 1.8467 / 23.8 |  |
| 22 | -129.798 | 0.2 | air |  |
| 23 | 52.8037 | 10.0893 | 1.8467 / 23.8 |  |
| 24 | 118.3083 | 31.4312 | air |  |
| 25 | -129.1771 | 6.7237 | 1.48923 / 68.9 |  |
| 26 | -43.5794 | 0.9637 | air |  |
| 27 | -46.5583 | 2 | 1.74151 / 27.2 |  |
| 28 | 46.7198 | 71.9955 | air |  |
| 29 | -1609.7027 | 8.6415 | 1.72562 / 54.8 |  |
| 30 | -82.3263 | 97.9583 | air |  |
| 31 | 159.1833 | 2 | 1.59089 / 42.6 |  |
| 32 | 78.5592 | 12.8653 | air |  |
| 33 | 123.0805 | 4.5393 | 1.8467 / 23.8 |  |
| 34 | -738.2322 | 39.8854 | air |  |
| 35 | infinity | 62.5452 | air | stop |
| 36 | 113.8137 | 2 | 1.80499 / 32.0 |  |
| 37 | 59.8294 | 7.7028 | air |  |
| 38 | 104.6056 | 8.5998 | 1.55032 / 75.5 |  |
| 39 | -61.8523 | 0.2 | air |  |
| 40 | -84.8638 | 2 | 1.80397 / 28.3 |  |
| 41 | 87.695 | 0.5027 | air |  |
| 42 | 87.8524 | 9.8619 | 1.55032 / 75.5 |  |
| 43 | -59.6784 | 0.9118 | air |  |
| 44 | -55.2703 | 2.5 | 1.80262 / 28.6 |  |
| 45 | -114.3682 | 0.2 | air |  |
| 46 | 88.8784 | 6.9343 | 1.73116 / 54.4 |  |
| 47 | -261.4075 | 10 | air |  |
| 48 | infinity | 95 | 1.5168 / 64.2 | plane plate |
| 49 | infinity | d49 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | Table 10 |
| f_2 | focal length | position 2 | 9 | mm | 0.036 | printed | Table 10 |
| f_3 | focal length | position 3 | 9 | mm | 0.036 | printed | Table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. The patent
  prints focal length and F-number with a minus sign. The signs are dropped here.
- The picture is thrown on a dome. The screen is a sphere with the radius 4200, 2100 or 7350 mm for
  the three distances. The distance is counted along the axis.
- The printed height of the picture on the display is 14.4061 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
