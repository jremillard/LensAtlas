# Super wide zoom lens, 11 elements, 2.22 to 3.11 mm, f/1.4

- lens: US5877901A/embodiment-5
- source: US5877901A
- example: Embodiment 5
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.22 to 3.11
- f_number: 1.4
- half_field_deg: 90 to 82.1
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide zoom lens for a small image sensor, by Asahi Kogaku (Pentax), with spherical surfaces
only. A negative group in front and a positive one behind it move for zooming; at the wide end it
sees half the space in front of it. In this embodiment the second group and the rear group move
together.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d21 | bf |
|---|---|---|---|---|---|---|
| 1 | 2.22 | 1.4 | 90 | 18.97 | 2.56 | -0.001776 |
| 2 | 2.63 | 1.4 | 90 | 11.19 | 3.23 | 0.00559 |
| 3 | 3.11 | 1.4 | 82.1 | 4.7 | 4.03 | -0.002573 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.09 | 1.01 | 1.7725 / 49.6 | element 1 |
| 2 | 10.294 | 5.7 | air |  |
| 3 | -61.646 | 1.73 | 1.60311 / 60.7 | element 2 |
| 4 | 38.745 | 2.91 | air |  |
| 5 | -12.183 | 1.93 | 1.804 / 46.6 | element 3 |
| 6 | 8.855 | 7.06 | 1.74077 / 27.8 | element 4 |
| 7 | -19.82 | d7 | air |  |
| 8 | 292.729 | 7.6 | 1.70154 / 41.2 | element 5 |
| 9 | -10.773 | 1.2 | 1.84666 / 23.8 | element 6 |
| 10 | -20.276 | 0.1 | air |  |
| 11 | 14.884 | 2.51 | 1.7725 / 49.6 | element 7 |
| 12 | 174.157 | 1.9 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.1 | filter, stop |
| 14 | infinity | 1.9 | air |  |
| 15 | -19.479 | 2.7 | 1.84666 / 23.8 | element 8 |
| 16 | 7.755 | 3.8 | 1.64769 / 33.8 | element 9 |
| 17 | -41.543 | 0.1 | air |  |
| 18 | 54.109 | 4.72 | 1.6968 / 55.5 | element 10 |
| 19 | -17.172 | 0.1 | air |  |
| 20 | 12.827 | 3.01 | 1.7725 / 49.6 | element 11 |
| 21 | 65.826 | d21 | air |  |
| 22 | infinity | 3.5 | 1.49782 / 66.8 | cover glass |
| 23 | infinity | bf | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.22 | mm | 0.00888 | printed | table 6 |
| f_2 | focal length | position 2 | 2.63 | mm | 0.01052 | printed | table 6 |
| f_3 | focal length | position 3 | 3.11 | mm | 0.01244 | printed | table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: not marked in the table. The text puts it between the positive second group and the third
  group, next to the plane filter that is taken as the stop here.
- The patent prints the distance from the last lens to the image, with the cover glass turned into
  air, as 4.90, 5.57 and 6.37 mm. This is the last space plus the reduced thickness of the cover
  glass, so the image lies on the back of the glass.
- Field: super wide-angle lens with strong distortion. The printed image heights are 2.47, 2.94 and
  3.40 mm. Table 6 gives 90 degrees as the largest value, where the lens may see even more.
- The table was read by an AI from the text of the patent and traced before it was taken.
