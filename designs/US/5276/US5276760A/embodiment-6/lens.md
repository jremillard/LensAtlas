# Zoom lens, 12 elements, -29.354 to 4.478 mm

- lens: US5276760A/embodiment-6
- source: US5276760A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: -29.354 to 4.478
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Optical device for photographing images
formed from optical fiber bundles". It has 12 elements with spherical surfaces only. The focal
length is -29.354 to 4.478 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 0.2764 from surface 1.
- Stop: surface 15.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.271.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | d15 | d18 | d21 | d36 |
|---|---|---|---|---|---|---|---|---|
| 1 | -29.354 | not given | not given | 0.2764 | 2.975 | 1.641 | 13.084 | 0.929544 |
| 2 | 20.759 | not given | not given | 0.2764 | 0.535 | 8.131 | 9.034 | 0.920397 |
| 3 | 4.478 | not given | not given | 0.2764 | 3.036 | 12.177 | 2.486 | 0.901769 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4607 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.7259 | air |  |
| 3 | infinity | 0.3041 | 1.51633 / 64.15 |  |
| 4 | infinity | 0.2488 | 1.54869 / 45.55 |  |
| 5 | infinity | 0.0553 | air |  |
| 6 | -55.9283 | 0.9214 | 1.51823 / 58.96 | element 1 |
| 7 | -3.0406 | 0.2856 | air |  |
| 8 | 5.2538 | 1.0135 | 1.6223 / 53.2 | element 2 |
| 9 | -5.2538 | 0.5068 | air |  |
| 10 | -6.6535 | 0.82 | 1.74 / 28.29 | element 3 |
| 11 | 2.2151 | 1.677 | 1.53256 / 45.91 | element 4 |
| 12 | -8.8501 | 2.1837 | air |  |
| 13 | -17.2763 | 1.3637 | 1.53256 / 45.91 | element 5 |
| 14 | -5.1617 | 0.4515 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 14.9747 | 3.5843 | 1.51633 / 64.15 | element 6 |
| 17 | -14.9747 | 1.8428 | 1.5927 / 35.29 | element 7 |
| 18 | infinity | d18 | air |  |
| 19 | -50.0829 | 0.9214 | 1.6968 / 55.52 | element 8 |
| 20 | 3.8128 | 1.3821 | 1.834 / 37.16 | element 9 |
| 21 | 7.1344 | d21 | air |  |
| 22 | infinity | 0.4118 | air |  |
| 23 | -54.2046 | 1.169 | 1.76182 / 26.55 | element 10 |
| 24 | 27.3666 | 1.5864 | 1.72916 / 54.68 | element 11 |
| 25 | -16.9711 | 0.3937 | air |  |
| 26 | 20.4547 | 1.4578 | 1.7 / 48.08 | element 12 |
| 27 | 51.9027 | 15.7312 | air |  |
| 28 | infinity | 1.3821 | air |  |
| 29 | infinity | 21.9755 | 1.54869 / 45.55 |  |
| 30 | infinity | 0.0921 | air |  |
| 31 | infinity | 0.9214 | 1.52287 / 59.9 |  |
| 32 | infinity | 5.4363 | air |  |
| 33 | infinity | 1.3821 | 1.51633 / 64.15 |  |
| 34 | infinity | 10.0341 | air |  |
| 35 | infinity | 0.3686 | 1.51633 / 64.15 |  |
| 36 | infinity | d36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -29.354 | mm | 0.117 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 20.759 | mm | 0.083 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 4.478 | mm | 0.0179 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Magnifications of the lens groups: beta12 = -7.3913, -7.7110, -7.3908; beta3 = -0.62332, -1.00198,
  -1.61416; beta4 = -1.7015. Their products are 4 to 10 percent larger than the magnifications
  traced from the table.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object: the end of an optical fiber bundle. The patent prints "object point 0.2764"; this is read
  as its distance in front of surface 1. The image then stays 0.9 behind the last surface at all
  positions.
- The printed range of image heights is 1.4236 to 3.271. The largest is given above.
