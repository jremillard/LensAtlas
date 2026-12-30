# Super wide zoom lens, 11 elements, 1.6 to 3.3 mm, f/1.4

- lens: US5877901A/embodiment-3
- source: US5877901A
- example: Embodiment 3
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.6 to 3.3
- f_number: 1.4
- half_field_deg: 90 to 75.2
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide zoom lens for a small image sensor, by Asahi Kogaku (Pentax), with spherical surfaces
only. A negative group in front and a positive one behind it move for zooming; at the wide end it
sees half the space in front of it.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | bf |
|---|---|---|---|---|---|---|
| 1 | 1.6 | 1.4 | 90 | 20.34 | 1.46 | 0.000478 |
| 2 | 2.4 | 1.4 | 90 | 8.97 | 5.52 | 0.002351 |
| 3 | 3.3 | 1.4 | 75.2 | 2.72 | 10.13 | 0.000718 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.212 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 8.102 | 5.71 | air |  |
| 3 | -172.558 | 1.73 | 1.60311 / 60.7 | element 2 |
| 4 | 32.182 | 2.91 | air |  |
| 5 | -15.229 | 1.93 | 1.804 / 46.6 | element 3 |
| 6 | 8.356 | 7.06 | 1.74077 / 27.8 | element 4 |
| 7 | -21.591 | d7 | air |  |
| 8 | -28.11 | 7.6 | 1.70154 / 41.2 | element 5 |
| 9 | -9.615 | 1.21 | 1.84666 / 23.8 | element 6 |
| 10 | -17.296 | 0.1 | air |  |
| 11 | 23.921 | 2.51 | 1.7725 / 49.6 | element 7 |
| 12 | -92.9 | d12 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.1 | filter, stop |
| 14 | infinity | 2 | air |  |
| 15 | -15.249 | 2.7 | 1.84666 / 23.8 | element 8 |
| 16 | 9.847 | 3.8 | 1.64769 / 33.8 | element 9 |
| 17 | -39.081 | 0.1 | air |  |
| 18 | 27.821 | 4.72 | 1.6968 / 55.5 | element 10 |
| 19 | -19.16 | 0.1 | air |  |
| 20 | 11.901 | 3.01 | 1.7725 / 49.6 | element 11 |
| 21 | 40.546 | 5.74 | air |  |
| 22 | infinity | 3.5 | 1.49782 / 66.8 | cover glass |
| 23 | infinity | bf | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.6 | mm | 0.0064 | printed | table 6 |
| f_2 | focal length | position 2 | 2.4 | mm | 0.0096 | printed | table 6 |
| f_3 | focal length | position 3 | 3.3 | mm | 0.0132 | printed | table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: not marked in the table. The text puts it between the positive second group and the third
  group, next to the plane filter that is taken as the stop here.
- The patent prints the distance from the last lens to the image, with the cover glass turned into
  air, as 8.08 mm. This is the last space plus the reduced thickness of the cover glass, so the
  image lies on the back of the glass.
- Field: super wide-angle lens with strong distortion. The printed image heights are 1.80, 2.71 and
  3.50 mm. Table 6 gives 90 degrees as the largest value, where the lens may see even more.
- The table was read by an AI from the text of the patent and traced before it was taken.
