# Fisheye projection lens for a planetarium, 27 elements, 5.18 mm, f/2.5

- lens: US8270074B2/example-2
- source: US8270074B2
- example: Example 2, in text.md
- type: projection lens
- elements: 27
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.18
- f_number: 2.5
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye projection lens for a planetarium by Konica Minolta from the patent "Magnified-projection
optical system and digital type planetarium device". It has 27 elements with spherical surfaces
only. The focal length is 5.18 mm at f/2.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 6250 from surface 1.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.304 | 5.37 | 1.5168 / 64.20 |  |
| 2 | 37.873 | 12.88 | air |  |
| 3 | 88.754 | 3.02 | 1.62041 / 60.34 |  |
| 4 | 24.357 | 12.79 | air |  |
| 5 | 182.335 | 2.35 | 1.65844 / 50.85 |  |
| 6 | 20.257 | 12.93 | air |  |
| 7 | -24.875 | 2.01 | 1.744 / 44.90 |  |
| 8 | -281.494 | 10.53 | air |  |
| 9 | -79.05 | 2.01 | 1.80518 / 25.46 |  |
| 10 | 219.537 | 1.37 | air |  |
| 11 | 240.395 | 10.17 | 1.60342 / 38.01 |  |
| 12 | -31.592 | 0.07 | air |  |
| 13 | 243.462 | 4.92 | 1.60342 / 38.01 |  |
| 14 | -93.196 | 0.07 | air |  |
| 15 | 38.484 | 6.9 | 1.5168 / 64.20 |  |
| 16 | 718.601 | 23.83 | air |  |
| 17 | 13.942 | 2.01 | 1.7552 / 27.53 |  |
| 18 | 10.166 | 9.45 | air |  |
| 19 | infinity | 1.33 | air | stop |
| 20 | 2872.66 | 1.68 | 1.744 / 44.90 |  |
| 21 | 14.802 | 2.93 | 1.5168 / 64.20 |  |
| 22 | -37.436 | 6.87 | air |  |
| 23 | 30.428 | 4.95 | 1.497 / 81.61 |  |
| 24 | -21.769 | 0.2 | air |  |
| 25 | -136.321 | 2.01 | 1.8061 / 40.73 |  |
| 26 | 20.512 | 2.35 | air |  |
| 27 | 38.83 | 4.46 | 1.497 / 81.61 |  |
| 28 | -33.882 | 0.2 | air |  |
| 29 | 28.787 | 5.3 | 1.497 / 81.61 |  |
| 30 | -39.263 | 6.78 | air |  |
| 31 | infinity | 4.03 | 1.5168 / 64.17 | plane plate |
| 32 | infinity | 8.39 | air |  |
| 33 | infinity | 76.47 | air |  |
| 34 | 49.676 | 8 | 1.497 / 81.61 |  |
| 35 | -64.928 | 0.3 | air |  |
| 36 | 55.221 | 6 | 1.497 / 81.61 |  |
| 37 | -256.735 | 3.9 | air |  |
| 38 | -46.785 | 4 | 1.7433 / 49.22 |  |
| 39 | 108.213 | 3.5 | air |  |
| 40 | 59.46 | 8 | 1.497 / 81.61 |  |
| 41 | -48.172 | 0.3 | air |  |
| 42 | 26.624 | 6.5 | 1.497 / 81.61 |  |
| 43 | 68.863 | 5.06 | air |  |
| 44 | -173.041 | 5.2 | 1.56883 / 56.04 |  |
| 45 | 15.532 | 7.45 | air |  |
| 46 | infinity | 7.45 | air |  |
| 47 | -15.532 | 5.2 | 1.56883 / 56.04 |  |
| 48 | 173.041 | 5.06 | air |  |
| 49 | -68.863 | 6.5 | 1.497 / 81.61 |  |
| 50 | -26.624 | 0.3 | air |  |
| 51 | 48.172 | 8 | 1.497 / 81.61 |  |
| 52 | -59.46 | 3.5 | air |  |
| 53 | -108.213 | 4 | 1.7433 / 49.22 |  |
| 54 | 46.785 | 3.9 | air |  |
| 55 | 256.735 | 6 | 1.497 / 81.61 |  |
| 56 | -55.221 | 0.3 | air |  |
| 57 | 64.928 | 8 | 1.497 / 81.61 |  |
| 58 | -49.676 | 13.5 | air |  |
| 59 | infinity | 88 | 1.5168 / 64.20 | plane plate |
| 60 | infinity | 5.5 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.18 | mm | 0.0207 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 9 is printed as 79.050, -79.050 is meant, as in example
  1. Only then do the front lenses have the printed focal length.
- Misprint corrected: the radius of surface 37 is printed as 256.735, -256.735 is meant. The two
  halves of the rear part are mirror images of each other, and surface 55 has 256.735. Only then is
  the image sharp at the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
