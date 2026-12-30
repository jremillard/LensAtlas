# Zoom lens, 9 elements, 36 to 77.4 mm, f/3.5 to 6.5

- lens: US5270857A/example-4
- source: US5270857A
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 77.4
- f_number: 3.5 to 6.5
- half_field_deg: 31.7 to 15.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system for stabilizing an image". It
has 9 elements and 2 aspheric surfaces. The focal length is 36 to 77.4 mm at f/3.5 to 6.5, with a
half field of 31.7 to 15.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.5 | 31.7 | 20.84 | 4.52 | 21.57843 |
| 2 | 60.5 | not given | not given | 7.64 | 2.23 | 39.561742 |
| 3 | 77.4 | 6.5 | 15.15 | 0.84 | 2.74 | 47.132035 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -196.77 | 1.7 | 1.69680 / 47.5 | element 1 |
| 2 | 20.73 | 3.46 | air |  |
| 3 | 24.02 | 3.8 | 1.72825 / 28.5 | element 2, asphere |
| 4 | 55.05 | d4 | air |  |
| 5 | 27.98 | 3 | 1.69680 / 55.5 | element 3 |
| 6 | -315.29 | 0.27 | air |  |
| 7 | 13.57 | 3.2 | 1.56965 / 51.3 | element 4 |
| 8 | 106.57 | 0.52 | air |  |
| 9 | -108.6 | 2.6 | 1.80518 / 25.4 | element 5 |
| 10 | 12.98 | 2.74 | air |  |
| 11 | 31 | 3.5 | 1.66446 / 35.8 | element 6 |
| 12 | -29.88 | 1.2 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -899.57 | 2.5 | 1.56090 / 35.9 | element 7 |
| 15 | -15.78 | 1.63 | air | asphere |
| 16 | -13.1 | 1 | 1.80610 / 40.9 | element 8 |
| 17 | 33.08 | 0.15 | air |  |
| 18 | 34.12 | 2.5 | 1.58347 / 30.2 | element 9 |
| 19 | 555.62 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.202E-06 | -4.505E-09 | 5.615E-12 |
| 15 | 0 | -1.537E-05 | 3.07E-07 | -5.578E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 77.4 | mm | 0.31 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The patent prints 2 omega = 30.3 to 63.4 degrees beside f = 36 to 77.4. The larger angle belongs
  to the short focal length: 36 mm and 31.7 degrees give an image height of 22 mm, 77.4 mm and 15.15
  degrees give 21 mm.
- The space d4 at 36 mm is printed as 22.84, which gives a focal length of 34.43 mm. 20.84 gives
  36.05 mm, and the other two positions fit as printed. The number was changed.
