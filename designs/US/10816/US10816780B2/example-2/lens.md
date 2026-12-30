# Fisheye projection lens with an image inside, 22 elements, 9.7 mm, f/2.5001 to 2.5001

- lens: US10816780B2/example-2
- source: US10816780B2
- example: Example 2, in text.md
- type: projection lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 9.7
- f_number: 2.5001 to 2.5001
- half_field_deg: 90.1
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye projection lens with an image inside by Panasonic from the patent "Lens system, and image
projection apparatus and imaging apparatus that include the same". It has 22 elements with spherical
surfaces only. The focal length is 9.7 mm at f/2.5001 to 2.5001, with a half field of 90.1 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 33.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d12 | d16 | d48 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 9.7 | 2.50008 | 90.1 | 2.0038 | 6.3621 | 9.03286 | 4000 |
| 2 | 9.7 | 2.50014 | 90.1 | 2 | 6.3659 | 9.05591 | 2000 |
| 3 | 9.7 | 2.50006 | 90.1 | 2.0052 | 6.3606 | 9.02289 | 7000 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.053 | 3.5 | 1.8467 / 23.8 |  |
| 2 | 33.988 | 13.2347 | air |  |
| 3 | 112.9093 | 2.5 | 1.8042 / 46.5 |  |
| 4 | 22.7818 | 18.4038 | air |  |
| 5 | -240.9533 | 15 | 1.56865 / 42.3 |  |
| 6 | -68.7242 | 12.7732 | air |  |
| 7 | -109.638 | 15 | 1.71625 / 55.2 |  |
| 8 | -17.3103 | 0.6495 | air |  |
| 9 | -16.985 | 2 | 1.84094 / 23.9 |  |
| 10 | 380.4398 | 1.2214 | air |  |
| 11 | 208.6081 | 7.1993 | 1.59107 / 61.9 |  |
| 12 | -31.7568 | d12 | air |  |
| 13 | 157.687 | 8.6368 | 1.48809 / 70.3 |  |
| 14 | -51.42 | 30.2075 | air |  |
| 15 | -32.9631 | 5 | 1.59774 / 38.0 |  |
| 16 | 356.3772 | d16 | air |  |
| 17 | -185.3001 | 11.9154 | 1.8467 / 23.8 |  |
| 18 | -49.9662 | 0.2 | air |  |
| 19 | 150.6028 | 9.2568 | 1.8467 / 23.8 |  |
| 20 | -288.9782 | 0.2 | air |  |
| 21 | 51.7633 | 15 | 1.8467 / 23.8 |  |
| 22 | 82.298 | 38.1398 | air |  |
| 23 | -336.9482 | 15 | 1.62948 / 59.7 |  |
| 24 | -46.1085 | 1.7469 | air |  |
| 25 | -40.048 | 6.1244 | 1.79934 / 40.0 |  |
| 26 | 55.0121 | 71.8014 | air |  |
| 27 | -1336.5898 | 7.8171 | 1.8042 / 46.5 |  |
| 28 | -74.7937 | 0.2 | air |  |
| 29 | 159.0038 | 5.2358 | 1.81155 / 24.7 |  |
| 30 | -275.3743 | 3.1672 | air |  |
| 31 | -121.2907 | 2 | 1.59229 / 56.6 |  |
| 32 | 334.6108 | 61.2504 | air |  |
| 33 | infinity | 51.6531 | air | stop |
| 34 | 158.427 | 2 | 1.80033 / 28.2 |  |
| 35 | 69.496 | 6.4557 | air |  |
| 36 | 207.4867 | 8.5685 | 1.55032 / 75.5 |  |
| 37 | -47.0651 | 0.9253 | air |  |
| 38 | -47.6147 | 2 | 1.80376 / 27.0 |  |
| 39 | -431.0733 | 0.2 | air |  |
| 40 | 106.2001 | 11.0952 | 1.55032 / 75.5 |  |
| 41 | -52.5466 | 0.731 | air |  |
| 42 | -51.2894 | 2.5 | 1.80414 / 27.7 |  |
| 43 | -94.4238 | 0.7917 | air |  |
| 44 | 139.577 | 6.0315 | 1.73004 / 54.5 |  |
| 45 | -227.1972 | 0.3009 | air |  |
| 46 | infinity | 10 | air |  |
| 47 | infinity | 95 | 1.5168 / 64.2 | plane plate |
| 48 | infinity | d48 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.7 | mm | 0.0388 | printed | Table 4 |
| f_2 | focal length | position 2 | 9.7 | mm | 0.0388 | printed | Table 4 |
| f_3 | focal length | position 3 | 9.7 | mm | 0.0388 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. The patent
  prints focal length and F-number with a minus sign. The signs are dropped here.
- The picture is thrown on a dome. The screen is a sphere with the radius 4050, 2025 or 7100 mm for
  the three distances. The distance is counted along the axis.
- The printed height of the picture on the display is 15.3148 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
