# Zoom projection lens, 12 elements, 159.81 to 319.62 mm, f/4.4 to 5.1

- lens: US5600490A/example-6
- source: US5600490A
- example: Numerical Example 6 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 159.81 to 319.62
- f_number: 4.4 to 5.1
- half_field_deg: 17.3 to 8.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens for projecting video
image". It has 12 elements with spherical surfaces only. The focal length is 159.81 to 319.62 mm at
f/4.4 to 5.1, with a half field of 17.3 to 8.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d21 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 159.81 | 4.4 | 17.3 | 7.76 | 68.28 | 0 | 201.5 | 15.06003 |
| 2 | 223.73 | not given | not given | 15.16 | 41.42 | 19.46 | 201.5 | 15.05365 |
| 3 | 319.62 | 5.1 | 8.9 | 21.51 | 11.18 | 43.35 | 201.5 | 15.07726 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.117 | 4.1 | 1.80518 / 25.4 | element 1 |
| 2 | 56.547 | 14.32 | 1.62299 / 58.2 | element 2 |
| 3 | 376.107 | 0.2 | air |  |
| 4 | 131.232 | 7.5 | 1.60311 / 60.7 | element 3 |
| 5 | 5907.166 | d5 | air |  |
| 6 | -266.996 | 2.5 | 1.51742 / 52.4 | element 4 |
| 7 | 48.093 | 12.2 | air |  |
| 8 | -114.06 | 2.3 | 1.65844 / 50.9 | element 5 |
| 9 | 45.038 | 8.46 | 1.80518 / 25.4 | element 6 |
| 10 | 258.949 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 151.424 | 9.11 | 1.713 / 53.8 | element 7 |
| 13 | -85.221 | 0.93 | air |  |
| 14 | -72.101 | 2.95 | 1.51742 / 52.4 | element 8 |
| 15 | -206.083 | 11.81 | air |  |
| 16 | -117.89 | 3.22 | 1.69895 / 30.1 | element 9 |
| 17 | 148.782 | 0.9 | air |  |
| 18 | 208.642 | 9.21 | 1.618 / 63.4 | element 10 |
| 19 | -98.681 | 0.2 | air |  |
| 20 | -651.299 | 3.98 | 1.6968 / 55.5 | element 11 |
| 21 | -222.928 | d21 | air |  |
| 22 | infinity | d22 | air |  |
| 23 | 140 | 13.5 | 1.51633 / 64.2 | element 12 |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 159.81 | mm | 0.639 | printed | Numerical Example 6 in text.md |
| f_2 | focal length | position 2 | 223.73 | mm | 0.895 | printed | Numerical Example 6 in text.md |
| f_3 | focal length | position 3 | 319.62 | mm | 1.28 | printed | Numerical Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image stays in place within 0.03 mm at all printed positions, which confirms the table.
- The patent prints r6 = -226.996. This is a misprint for -266.996: only then all three printed
  focal lengths follow (159.80, 223.73 and 319.60 against 157.02, 220.36 and 315.52) and the image
  stays in place.
- Surface 22 is a second stop that stands still.
- The table was read by an AI from the text of the patent and traced before it was taken.
