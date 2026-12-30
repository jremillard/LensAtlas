# Zoom lens for measuring light in a photo printer, with a close-up lens, f/2 to 2.04

- lens: US5303086A/embodiment-1
- source: US5303086A
- example: Table 2 in text.md
- type: zoom lens for photo printing
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: -152 to 71.64
- f_number: 2 to 2.04
- magnification: -1/14.3 to -1/2.5
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens for photo printing by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens with
close-up lens". It has 16 elements with spherical surfaces only. The focal length is -152 to 71.64
mm at f/2 to 2.04. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The text says d line. The values are those of the e line (546.1 nm) of known glasses (1.48915 /
  70.2, 1.81264 / 25.4), so they are used at that wavelength. The Abbe numbers are those of the d
  line.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 5. No expected value depends on it.
- Aperture: see the table.
- Field: image heights up to 48.83.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d4 | d9 | d14 | d16 | d30 | F-number |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.21 | 165.96 | 15.86 | 1.75 | 29.99 | 4.39 | 21.02298 | 2 |
| 2 | 71.64 | 165.87 | 0.5 | 18.99 | 9.44 | 7.71 | 20.98652 | 2.04 |
| 3 | -152 | 165.73 | 0.5 | 31.62 | 2.91 | 1.6 | 21.05017 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.52 | 6.95 | 1.59143 / 61.2 | element 1 |
| 2 | -93.963 | 0.79 | air |  |
| 3 | -75.188 | 2.45 | 1.81264 / 25.4 | element 2 |
| 4 | -137.43 | d4 | air |  |
| 5 | 103.56 | 1.78 | 1.79191 / 25.7 | element 3 |
| 6 | 48.17 | 9 | 1.59143 / 61.2 | element 4 |
| 7 | -130.9 | 0.3 | air |  |
| 8 | 41.58 | 4.95 | 1.57088 / 63.1 | element 5 |
| 9 | 102.56 | d9 | air |  |
| 10 | 102.56 | 0.82 | 1.72341 / 50.3 | element 6 |
| 11 | 17.996 | 4.95 | air |  |
| 12 | -22.222 | 0.82 | 1.72341 / 50.3 | element 7 |
| 13 | 19.881 | 3.87 | 1.81262 / 25.5 | element 8 |
| 14 | -243.36 | d14 | air |  |
| 15 | -33.898 | 0.82 | 1.72794 / 38 | element 9 |
| 16 | -342.06 | d16 | air |  |
| 17 | 253.16 | 7.55 | 1.76167 / 27.5 | element 10 |
| 18 | -30.918 | 6.7 | air |  |
| 19 | -106.38 | 6.75 | 1.59143 / 61.2 | element 11 |
| 20 | -44.002 | 1.44 | air |  |
| 21 | -17.361 | 5.52 | 1.81264 / 25.4 | element 12 |
| 22 | -27.175 | 13.8 | air |  |
| 23 | -175 | 1.3 | 1.81264 / 25.4 | element 13 |
| 24 | 38.61 | 1.62 | air |  |
| 25 | 170.63 | 4.35 | 1.62286 / 60.3 | element 14 |
| 26 | -33.784 | 0.2 | air |  |
| 27 | 34.247 | 6.59 | 1.48915 / 70.2 | element 15 |
| 28 | -34.247 | 7 | air |  |
| 29 | infinity | 21 | 1.51825 / 64.1 | element 16 |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.21 | mm | 0.0728 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 71.64 | mm | 0.287 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | -152 | mm | 0.608 | printed | Table 2 in text.md |
| fg_1 | focal length of a group | surfaces 1 to 4 alone | 168.3 | mm | 0.06 | printed | the text behind the lens table |
| fg_2 | focal length of a group | surfaces 5 to 9 alone | 61.72 | mm | 0.06 | printed | the text behind the lens table |
| fg_3 | focal length of a group | surfaces 10 to 14 alone | -16.4 | mm | 0.06 | printed | the text behind the lens table |
| fg_4 | focal length of a group | surfaces 15 to 16 alone | -51.75 | mm | 0.06 | printed | the text behind the lens table |
| fg_5 | focal length of a group | surfaces 17 to 28 alone | 39.09 | mm | 0.06 | printed | the text behind the lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnifications but not the object distances. They are calculated here from
  the table. The image then stays at the same place at all positions.
- The first position is without the prism in front of the lens, the others with it (space d4
  changes). The prism itself has no numbers in the text and is left out, so the object distances of
  positions 2 and 3 are those in air.
- Negative focal lengths are right: at the largest magnification the lens images only with a near
  object.
- The printed effective F-number is 2.0 at any magnification.
- The third F-number is printed as "--", because the focal length is negative there.
- The table was read by an AI from the text of the patent and traced before it was taken.
