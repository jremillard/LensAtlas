# Zoom lens, 9 elements, 3.2709 to 9.4082 mm, f/2.8073 to 4.9727

- lens: US6995922B2/embodiment-13
- source: US6995922B2
- example: Numerical data 13, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.2709 to 9.4082
- f_number: 2.8073 to 4.9727
- half_field_deg: 42.2 to 15.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus
having the same". It has 9 elements with 6 aspheric surfaces. The focal length is 3.2709 to 9.4082
mm at f/2.8073 to 4.9727, with a half field of 42.2 to 15.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.27089 | 2.8073 | 42.2 | 1.38761 | 7.17738 | 6.68143 | 1.14079 | 1.21121 | 0.90026 |
| 2 | 5.53615 | 3.389 | 25.5 | 5.87153 | 2.68886 | 4.73249 | 3.12406 | 1.19657 | 0.88113 |
| 3 | 9.40819 | 4.9727 | 15.8 | 7.66619 | 0.89882 | 0.9978 | 6.83407 | 1.20159 | 0.90016 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.472 | 11.3 | 1.68893 / 31.07 | asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 18.7311 | 2.4 | 1.788 / 47.37 | asphere |
| 4 | -28.7254 | d4 | air |  |
| 5 | -6.8934 | 0.8 | 1.7432 / 49.34 | asphere |
| 6 | 10.9555 | 0.6 | air | asphere |
| 7 | 24.416 | 1.5 | 1.84666 / 23.78 |  |
| 8 | -22.894 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 8.6848 | 2.8019 | 1.6935 / 53.21 | asphere |
| 11 | -11.8283 | 0.15 | air | asphere |
| 12 | 7.6193 | 2.0028 | 1.6968 / 55.53 |  |
| 13 | -37.5914 | 0.7 | 1.84666 / 23.78 |  |
| 14 | 4.3208 | d14 | air |  |
| 15 | 7.587 | 1.5 | 1.6968 / 55.53 |  |
| 16 | 15.1487 | d16 | air |  |
| 17 | 16.7801 | 2 | 1.6968 / 55.53 |  |
| 18 | infinity | 0.7 | air |  |
| 19 | infinity | 0.6 | 1.51633 / 64.14 | filter or cover glass |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 4.5902E-04 | -2.6743E-06 | 1.3133E-08 | 0 |
| 3 | 0 | 0 | -1.9867E-04 | -1.6733E-06 | 4.5618E-08 | 0 |
| 5 | 0 | 0 | 1.2906E-03 | 4.4242E-05 | -1.1377E-06 | 0 |
| 6 | 0 | 0 | 3.877E-04 | 8.2848E-05 | -6.2566E-07 | 0 |
| 10 | 0 | 0 | -2.996E-04 | -2.163E-05 | 4.105E-07 | 0 |
| 11 | 0 | 0 | 2.7796E-04 | -2.2527E-05 | 3.9507E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.27089 | mm | 0.0131 | printed | zoom data of numerical data 13 in text.md |
| f_2 | focal length | position 2 | 5.53615 | mm | 0.0221 | printed | zoom data of numerical data 13 in text.md |
| f_3 | focal length | position 3 | 9.40819 | mm | 0.0376 | printed | zoom data of numerical data 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 2 are the two faces of a prism that reflects the light once inside; the table
  unfolds the path.
- The half fields are those of tables 1 to 4 of the patent. At the widest position the outermost
  rays do not all pass with the full opening; the patent gives no edge radii.
- Misprint corrected: radius 10 is printed 6.1037, the value of embodiment 12. With it the focal
  lengths are 10 to 22 percent off. The radius 8.6848, calculated from the tele focal length, gives
  all three printed focal lengths and all three back distances (0.9002, 0.8810, 0.9001), so it is
  given here.
- The table was read by an AI from the text of the patent and traced before it was taken.
