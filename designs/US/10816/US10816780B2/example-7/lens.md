# Fisheye projection lens with an image inside, 23 elements, 8.65 mm, f/2.5001 to 2.5

- lens: US10816780B2/example-7
- source: US10816780B2
- example: Example 7, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 8.65
- f_number: 2.5001 to 2.5
- half_field_deg: 102
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye projection lens with an image inside by Panasonic from the patent "Lens system, and image
projection apparatus and imaging apparatus that include the same". It has 23 elements with spherical
surfaces only. The focal length is 8.65 mm at f/2.5001 to 2.5, with a half field of 102 degrees. The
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
| 1 | 8.65 | 2.50006 | 102 | 1.9902 | 6.2037 | 9.23441 | 4000 |
| 2 | 8.6499 | 2.50013 | 102 | 2 | 6.1939 | 9.25279 | 2000 |
| 3 | 8.65 | 2.50003 | 102 | 1.9859 | 6.208 | 9.22647 | 7000 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.2901 | 3.5 | 1.8042 / 46.5 |  |
| 2 | 32.4896 | 9.3161 | air |  |
| 3 | 52.8994 | 2.5 | 1.8042 / 46.5 |  |
| 4 | 21.3378 | 9.2787 | air |  |
| 5 | 126.8794 | 2 | 1.77252 / 49.4 |  |
| 6 | 18.5597 | 4.6101 | air |  |
| 7 | 22.8866 | 15 | 1.54903 / 46.3 |  |
| 8 | -64.8461 | 4.1595 | air |  |
| 9 | -66.3651 | 15 | 1.7292 / 54.7 |  |
| 10 | -13.6956 | 0.6161 | air |  |
| 11 | -13.6041 | 2 | 1.83688 / 24.0 |  |
| 12 | 284.156 | 1.8232 | air |  |
| 13 | 984.5148 | 8.1489 | 1.622 / 60.2 |  |
| 14 | -26.4106 | d14 | air |  |
| 15 | 93.5351 | 9.736 | 1.50466 / 68.5 |  |
| 16 | -53.1082 | 19.141 | air |  |
| 17 | -36.2887 | 3 | 1.66034 / 31.8 |  |
| 18 | 161.0031 | d18 | air |  |
| 19 | -329.5654 | 12.5276 | 1.8467 / 23.8 |  |
| 20 | -49.8142 | 0.2 | air |  |
| 21 | 298.5251 | 8.98 | 1.8467 / 23.8 |  |
| 22 | -140.2776 | 0.2 | air |  |
| 23 | 49.6047 | 15 | 1.8467 / 23.8 |  |
| 24 | 71.4856 | 37.1365 | air |  |
| 25 | -554.1223 | 10.4835 | 1.68855 / 40.6 |  |
| 26 | -51.0639 | 2.1946 | air |  |
| 27 | -42.223 | 2 | 1.81709 / 24.6 |  |
| 28 | 57.8009 | 72.17 | air |  |
| 29 | -1426.6231 | 8.1882 | 1.72592 / 54.8 |  |
| 30 | -82.05 | 95.8835 | air |  |
| 31 | 165.9013 | 4.7286 | 1.84346 / 24.2 |  |
| 32 | -226.1427 | 1.221 | air |  |
| 33 | -138.2994 | 2 | 1.59048 / 49.4 |  |
| 34 | 2751.3905 | 34.9198 | air |  |
| 35 | infinity | 60.5221 | air | stop |
| 36 | 165.5221 | 2 | 1.8038 / 31.4 |  |
| 37 | 65.2495 | 4.3366 | air |  |
| 38 | 165.656 | 8.7317 | 1.55032 / 75.5 |  |
| 39 | -46.7922 | 0.6358 | air |  |
| 40 | -49.6669 | 2 | 1.80382 / 27.9 |  |
| 41 | 280.4929 | 0.2 | air |  |
| 42 | 111.5854 | 10.8772 | 1.55032 / 75.5 |  |
| 43 | -49.2481 | 0.9652 | air |  |
| 44 | -46.2325 | 2.5 | 1.80573 / 28.3 |  |
| 45 | -77.1529 | 0.2 | air |  |
| 46 | 99.3338 | 6.9746 | 1.72987 / 54.6 |  |
| 47 | -254.9449 | 10 | air |  |
| 48 | infinity | 95 | 1.5168 / 64.2 | plane plate |
| 49 | infinity | d49 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.65 | mm | 0.0346 | printed | Table 19 |
| f_2 | focal length | position 2 | 8.6499 | mm | 0.0346 | printed | Table 19 |
| f_3 | focal length | position 3 | 8.65 | mm | 0.0346 | printed | Table 19 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. The patent
  prints focal length and F-number with a minus sign. The signs are dropped here.
- The picture is thrown on a dome. The screen is a sphere with the radius 5200, 2600 or 9100 mm for
  the three distances. The distance is counted along the axis.
- The printed height of the picture on the display is 15.3432 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
