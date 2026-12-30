# Zoom lens, 9 elements, 4.3944 to 12.6549 mm, f/2.8183 to 4.4487

- lens: US6995922B2/embodiment-10
- source: US6995922B2
- example: Numerical data 10, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3944 to 12.6549
- f_number: 2.8183 to 4.4487
- half_field_deg: 33.5 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus
having the same". It has 9 elements with 6 aspheric surfaces. The focal length is 4.3944 to 12.6549
mm at f/2.8183 to 4.4487, with a half field of 33.5 to 11.9 degrees. The table gives 3 positions.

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
| 1 | 4.39435 | 2.8183 | 33.5 | 0.9996 | 6.69639 | 5.58963 | 1.27582 | 1.19832 | 0.90011 |
| 2 | 7.47036 | 3.5292 | 20.4 | 4.05794 | 3.63775 | 3.35096 | 3.51436 | 1.19979 | 0.89837 |
| 3 | 12.65489 | 4.4487 | 11.9 | 6.79599 | 0.8999 | 0.9994 | 5.86556 | 1.19892 | 0.89981 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.628 | 7.2 | 1.84666 / 23.78 | asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 8.6973 | 2.4 | 1.8061 / 40.92 | asphere |
| 4 | -23.8351 | d4 | air |  |
| 5 | -9.2324 | 0.8 | 1.7432 / 49.34 | asphere |
| 6 | 6.3171 | 0.6 | air | asphere |
| 7 | 9.4464 | 1.4 | 1.84666 / 23.78 |  |
| 8 | 116.6983 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 8.1004 | 6.0304 | 1.6935 / 53.21 | asphere |
| 11 | -9.7486 | 0.15 | air | asphere |
| 12 | 11.9785 | 2.8414 | 1.51742 / 52.43 |  |
| 13 | -5.3173 | 0.7 | 1.84666 / 23.78 |  |
| 14 | 6.3164 | d14 | air |  |
| 15 | 9.8113 | 2.1 | 1.51742 / 52.43 |  |
| 16 | 167.1713 | d16 | air |  |
| 17 | 11.2264 | 1.6 | 1.58423 / 30.49 |  |
| 18 | infinity | 0.7 | air |  |
| 19 | infinity | 0.6 | 1.51633 / 64.14 | filter or cover glass |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 1.6305E-03 | -2.3942E-05 | 4.9451E-07 | 0 |
| 3 | 0 | 0 | -7.6763E-04 | 6.4278E-06 | -7.397E-08 | 0 |
| 5 | 0 | 0 | 1.1638E-03 | -2.2384E-05 | -1.8966E-07 | 0 |
| 6 | 0 | 0 | 3.0143E-04 | 3.1934E-06 | -2.3254E-06 | 0 |
| 10 | 0 | 0 | -4.675E-04 | 1.3749E-06 | -9.4928E-07 | 0 |
| 11 | 0 | 0 | 6.5795E-05 | -4.482E-06 | -6.3863E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.39435 | mm | 0.0176 | printed | zoom data of numerical data 10 in text.md |
| f_2 | focal length | position 2 | 7.47036 | mm | 0.0299 | printed | zoom data of numerical data 10 in text.md |
| f_3 | focal length | position 3 | 12.65489 | mm | 0.0506 | printed | zoom data of numerical data 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 2 are the two faces of a prism that reflects the light once inside; the table
  unfolds the path.
- The half fields are those of tables 1 to 4 of the patent. At the widest position the outermost
  rays do not all pass with the full opening; the patent gives no edge radii.
- Two misprints corrected: A8 of surface 11 is printed -6.3863E-06 and A8 of surface 5 -1.8966E-05.
  With -6.3863E-07 and -1.8966E-07 the spot over the field shrinks from 17 to 0.23 thousandths of
  the focal length at the middle position and from 2.9 to 0.14 at the tele position. No single
  change does this.
- The table was read by an AI from the text of the patent and traced before it was taken.
