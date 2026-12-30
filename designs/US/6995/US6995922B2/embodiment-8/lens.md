# Zoom lens, 9 elements, 4.6039 to 13.1994 mm, f/2.8634 to 4.5306

- lens: US6995922B2/embodiment-8
- source: US6995922B2
- example: Numerical data 8, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.6039 to 13.1994
- f_number: 2.8634 to 4.5306
- half_field_deg: 31.9 to 11.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus
having the same". It has 9 elements with 7 aspheric surfaces. The focal length is 4.6039 to 13.1994
mm at f/2.8634 to 4.5306, with a half field of 31.9 to 11.3 degrees. The table gives 3 positions.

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
| 1 | 4.60394 | 2.8634 | 31.9 | 0.99877 | 6.47386 | 5.54148 | 1.37738 | 1.19791 | 0.8997 |
| 2 | 7.80037 | 3.5902 | 18.4 | 3.91855 | 3.54652 | 3.31646 | 3.62339 | 1.19758 | 0.87855 |
| 3 | 13.19942 | 4.5306 | 11.3 | 6.5728 | 0.89974 | 0.99874 | 5.91816 | 1.19992 | 0.89957 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.452 | 8.2 | 1.80518 / 25.42 | asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 9.6078 | 2.3 | 1.788 / 47.37 | asphere |
| 4 | -36.5601 | d4 | air |  |
| 5 | -12.2968 | 0.8 | 1.7432 / 49.34 | asphere |
| 6 | 5.0653 | 0.6 | air | asphere |
| 7 | 7.3064 | 1.5 | 1.84666 / 23.78 |  |
| 8 | 30.2966 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 10.4103 | 5.8865 | 1.6935 / 53.21 | asphere |
| 11 | -6.939 | 0.15 | air | asphere |
| 12 | 8.4519 | 2.4987 | 1.51742 / 52.43 |  |
| 13 | -10.7434 | 0.7 | 1.84666 / 23.78 |  |
| 14 | 4.15 | d14 | air |  |
| 15 | 6.0955 | 1.8 | 1.48749 / 70.23 |  |
| 16 | 9.7078 | d16 | air |  |
| 17 | 8.7554 | 1.8 | 1.58423 / 30.49 | asphere |
| 18 | infinity | 0.7 | air |  |
| 19 | infinity | 0.6 | 1.51633 / 64.14 | filter or cover glass |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 9.5837E-04 | -1.1998E-05 | 1.1926E-07 | 0 |
| 3 | 0 | 0 | -5.2184E-04 | 1.4369E-06 | 1.3193E-08 | 0 |
| 5 | 0 | 0 | -8.5131E-04 | 1.2914E-04 | -5.4974E-06 | 0 |
| 6 | 0 | 0 | -1.8812E-03 | 1.7977E-04 | -1.1418E-05 | 0 |
| 10 | 0 | 0 | -9.0524E-04 | -1.4899E-05 | -2.7354E-06 | 0 |
| 11 | 0 | 0 | 2.0252E-04 | -1.5683E-05 | -2.5889E-07 | 0 |
| 17 | 0 | 0 | 1.3132E-04 | 2.2399E-05 | -2.5971E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.60394 | mm | 0.0184 | printed | zoom data of numerical data 8 in text.md |
| f_2 | focal length | position 2 | 7.80037 | mm | 0.0312 | printed | zoom data of numerical data 8 in text.md |
| f_3 | focal length | position 3 | 13.19942 | mm | 0.0528 | printed | zoom data of numerical data 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 2 are the two faces of a prism that reflects the light once inside; the table
  unfolds the path.
- The half fields are those of tables 1 to 4 of the patent. At the widest position the outermost
  rays do not all pass with the full opening; the patent gives no edge radii.
- The table was read by an AI from the text of the patent and traced before it was taken.
