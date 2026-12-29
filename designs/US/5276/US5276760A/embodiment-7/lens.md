# Zoom lens, 12 elements, -124.214 to 3.767 mm

- lens: US5276760A/embodiment-7
- source: US5276760A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: -124.214 to 3.767
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Optical device for photographing images
formed from optical fiber bundles". It has 12 elements with spherical surfaces only. The focal
length is -124.214 to 3.767 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 0.2764 from surface 1.
- Stop: surface 15.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.2713.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | d15 | d18 | d21 | d36 |
|---|---|---|---|---|---|---|---|---|
| 1 | -124.214 | not given | not given | 0.2764 | 2.975 | 1.641 | 13.085 | 0.929852 |
| 2 | 12.231 | not given | not given | 0.2764 | 0.535 | 8.132 | 9.034 | 0.934269 |
| 3 | 3.767 | not given | not given | 0.2764 | 3.036 | 12.178 | 2.487 | 0.94605 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4607 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.7259 | air |  |
| 3 | infinity | 0.3041 | 1.51633 / 64.15 |  |
| 4 | infinity | 0.2488 | 1.54869 / 45.55 |  |
| 5 | infinity | 0.0553 | air |  |
| 6 | -55.933 | 0.9215 | 1.51823 / 58.96 | element 1 |
| 7 | -3.0409 | 0.2857 | air |  |
| 8 | 5.2543 | 1.0136 | 1.6223 / 53.2 | element 2 |
| 9 | -5.2543 | 0.5068 | air |  |
| 10 | -6.654 | 0.8201 | 1.74 / 28.29 | element 3 |
| 11 | 2.2152 | 1.6771 | 1.53256 / 45.91 | element 4 |
| 12 | -8.8508 | 2.1839 | air |  |
| 13 | -17.2778 | 1.3638 | 1.53256 / 45.91 | element 5 |
| 14 | -5.1621 | 0.4515 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 14.9759 | 3.5846 | 1.51633 / 64.15 | element 6 |
| 17 | -14.9759 | 1.843 | 1.5927 / 35.29 | element 7 |
| 18 | infinity | d18 | air |  |
| 19 | -50.0871 | 0.9215 | 1.6968 / 55.52 | element 8 |
| 20 | 3.8131 | 1.3822 | 1.834 / 37.16 | element 9 |
| 21 | 7.135 | d21 | air |  |
| 22 | infinity | 0.4118 | air |  |
| 23 | 75.3209 | 1.3822 | 1.50137 / 56.4 | element 10 |
| 24 | -14.8764 | 0.2764 | air |  |
| 25 | 26.5985 | 2.3037 | 1.72 / 50.25 | element 11 |
| 26 | -9.3973 | 0.645 | 1.7495 / 35.27 | element 12 |
| 27 | 51.907 | 15.7325 | air |  |
| 28 | infinity | 1.3822 | air |  |
| 29 | infinity | 21.9773 | 1.54869 / 45.55 |  |
| 30 | infinity | 0.0921 | air |  |
| 31 | infinity | 0.9215 | 1.52287 / 59.9 |  |
| 32 | infinity | 5.4367 | air |  |
| 33 | infinity | 1.3822 | 1.51633 / 64.15 |  |
| 34 | infinity | 10.0349 | air |  |
| 35 | infinity | 0.3686 | 1.51633 / 64.15 |  |
| 36 | infinity | d36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -124.214 | mm | 0.497 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 12.231 | mm | 0.0489 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 3.767 | mm | 0.0151 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Magnifications of the lens groups: beta12 = -7.3713, -7.4110, -7.3908; beta3 = -0.62332, -1.00198,
  -1.61416; beta4 = -1.7795. Their products are 4 to 10 percent larger than the magnifications
  traced from the table.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object: the end of an optical fiber bundle. The patent prints "object point 0.2764"; this is read
  as its distance in front of surface 1. The image then stays 0.9 behind the last surface at all
  positions.
- The printed range of image heights is 1.4237 to 3.2713. The largest is given above.
