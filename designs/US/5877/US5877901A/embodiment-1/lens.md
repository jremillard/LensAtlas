# Super wide zoom lens, 11 elements, 1.61 to 3.11 mm, f/1.4 to 1.5

- lens: US5877901A/embodiment-1
- source: US5877901A
- example: Embodiment 1
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.61 to 3.11
- f_number: 1.4 to 1.5
- half_field_deg: 90 to 79.4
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
| 1 | 1.61 | 1.4 | 90 | 19.13 | 1.64 | 0.002386 |
| 2 | 2.4 | 1.4 | 90 | 8.94 | 5.09 | 0.003847 |
| 3 | 3.11 | 1.5 | 79.4 | 4.19 | 8.2 | 0.003047 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.478 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 7.668 | 5.63 | air |  |
| 3 | -137.71 | 1.26 | 1.6 / 60.7 | element 2 |
| 4 | 18.664 | 2.47 | air |  |
| 5 | -20.127 | 1.33 | 1.79348 / 50.6 | element 3 |
| 6 | 8 | 6.78 | 1.7544 / 27.0 | element 4 |
| 7 | -27.233 | d7 | air |  |
| 8 | -53.602 | 8 | 1.7 / 37.1 | element 5 |
| 9 | -7.267 | 1.03 | 1.85 / 25.2 | element 6 |
| 10 | -18.891 | 0.1 | air |  |
| 11 | 33.189 | 2.73 | 1.7725 / 49.6 | element 7 |
| 12 | -27.409 | d12 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.1 | filter, stop |
| 14 | infinity | 1.7 | air |  |
| 15 | -14.541 | 2.9 | 1.85 / 31.2 | element 8 |
| 16 | 11.097 | 3.3 | 1.51032 / 60.5 | element 9 |
| 17 | -22.765 | 0.1 | air |  |
| 18 | 26.979 | 4.59 | 1.6968 / 55.5 | element 10 |
| 19 | -15.548 | 0.26 | air |  |
| 20 | 10.011 | 2.5 | 1.7725 / 49.6 | element 11 |
| 21 | 17.679 | 5.36 | air |  |
| 22 | infinity | 3.5 | 1.49782 / 66.8 | cover glass |
| 23 | infinity | bf | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.61 | mm | 0.00644 | printed | table 6 |
| f_2 | focal length | position 2 | 2.4 | mm | 0.0096 | printed | table 6 |
| f_3 | focal length | position 3 | 3.11 | mm | 0.01244 | printed | table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: not marked in the table. The text puts it between the positive second group and the third
  group, next to the plane filter that is taken as the stop here.
- The patent prints the distance from the last lens to the image, with the cover glass turned into
  air, as 7.70 mm. This is the last space plus the reduced thickness of the cover glass, so the
  image lies on the back of the glass.
- Field: super wide-angle lens with strong distortion. The printed image heights are 1.88, 2.82 and
  3.50 mm. Table 6 gives 90 degrees as the largest value, where the lens may see even more.
- The table was read by an AI from the text of the patent and traced before it was taken.
