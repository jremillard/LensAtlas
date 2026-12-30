# Zoom lens with image stabilization, 11 elements, 1 to 9.46 mm

- lens: US5521758A/example-3
- source: US5521758A
- example: Example 3 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.46
- f_number: 1.85 to 2.6
- half_field_deg: 26.6 to 3.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable-magnification optical system capable
of image stabilization". It has 11 elements and 2 aspheric surfaces. The focal length is 1 to 9.46
mm at f/1.85 to 2.6, with a half field of 26.6 to 3.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d17 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 26.6 | 0.06 | 3.14 | 1.21 | 0.9207179 |
| 2 | 3.93 | not given | not given | 2.09 | 1.11 | 0.52 | 1.615565 |
| 3 | 9.46 | 2.6 | 3.05 | 2.95 | 0.24 | 1.24 | 0.9144604 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2659 | 1.58313 / 59.4 | element 1 |
| 2 | infinity | 0.31 | air | asphere |
| 3 | 6.0147 | 0.2347 | 1.80518 / 25.4 | element 2 |
| 4 | 3.0324 | 1.0168 | 1.62299 / 58.2 | element 3 |
| 5 | 19.2651 | 0.0313 | air |  |
| 6 | 3.8372 | 0.5632 | 1.7725 / 49.6 | element 4 |
| 7 | 12.5147 | 0.3 | air |  |
| 8 | infinity | d8 | air |  |
| 9 | 10.0075 | 0.1095 | 1.7725 / 49.6 | element 5 |
| 10 | 1.1435 | 0.369 | air |  |
| 11 | -2.7546 | 0.1095 | 1.6968 / 55.5 | element 6 |
| 12 | 1.5688 | 0.1721 | air |  |
| 13 | 1.9369 | 0.2659 | 1.84666 / 23.8 | element 7 |
| 14 | 9.5147 | d14 | air |  |
| 15 | infinity | 0.1721 | air | stop |
| 16 | 2.3914 | 0.438 | 1.58313 / 59.4 | element 8, asphere |
| 17 | -7.7627 | d17 | air |  |
| 18 | 2.3759 | 0.0939 | 1.84666 / 23.8 | element 9 |
| 19 | 1.1838 | 0.4693 | 1.51633 / 64.2 | element 10 |
| 20 | -16.2041 | 0.0235 | air |  |
| 21 | -208.7752 | 0.2659 | 1.60311 / 60.7 | element 11 |
| 22 | -3.6652 | 0.6257 | air |  |
| 23 | infinity | 0.7822 | 1.51633 / 64.2 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.3061E-04 | 0 | 0 | 0 |
| 16 | 3.28859 | -5.49762E-02 | -3.59539E-03 | -1.55306E-02 | -7.02882E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 3.93 | mm | 0.0157 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 9.46 | mm | 0.043 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a shortest focal length of 1.
- This lens can shift its picture against camera shake: one part of the first lens unit is tilted.
  The table is for the untilted lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
