# Camera lens, 10 elements, 100 mm, f/1.4

- lens: US4095873A/example-5
- source: US4095873A
- example: Example 5 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 47.25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Miniature and large aperture
retrofocus wide-angle photographic lens". It has 10 elements with spherical surfaces only. The focal
length is 100 mm at f/1.4, with a half field of 47.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 6.796 behind surface 12, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 427.02 | 34.858 | 1.618 / 63.4 | element 1 |
| 2 | 1503.451 | 0.485 | air |  |
| 3 | 139.474 | 7.069 | 1.62041 / 60.3 | element 2 |
| 4 | 77.004 | 29.367 | air |  |
| 5 | 129.595 | 5.908 | 1.618 / 63.4 | element 3 |
| 6 | 81.507 | 15.705 | air |  |
| 7 | 148.761 | 5.37 | 1.62041 / 60.3 | element 4 |
| 8 | 75.801 | 23.062 | air |  |
| 9 | infinity | 7.282 | 1.51633 / 64.1 | filter |
| 10 | infinity | 1.876 | air | filter |
| 11 | 357.74 | 89.76 | 1.78472 / 25.7 | element 5 |
| 12 | -674.3 | 13.592 | air |  |
| 13 | 628.8 | 56.899 | 1.72 / 50.2 | element 6 |
| 14 | -160.35 | 0.388 | air |  |
| 15 | -723.035 | 5.819 | 1.84666 / 23.9 | element 7 |
| 16 | 189.677 | 16.275 | air |  |
| 17 | 1358.156 | 47.573 | 1.757 / 47.9 | element 8 |
| 18 | -197.417 | 0.485 | air |  |
| 19 | 285.591 | 5.8 | 1.84666 / 23.9 | element 9 |
| 20 | 180.289 | 33.113 | 1.618 / 60.3 | element 10 |
| 21 | -450.927 | 178.806 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 5 in text.md |
| bf | paraxial focus from the last surface |  | 178.806 | mm | 0.1 | printed | Example 5 in text.md |
| f_a | focal length of groups A and B | surfaces 1 to 8 | -106.564 | mm | 0.4 | printed | text.md, below the table: F_A.B |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm lies between the C group and the D group; its exact place in this space is not
  printed.
- The lens is scaled to a focal length of 100 mm.
- The thicknesses d13 and d17 are missing in the text, d6 is taken from the claim. d13 = 5.819
  follows from the printed distance d_C.D = 166.458. d17 = 5.80 was calculated so that the focal
  length and the image distance come out as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
