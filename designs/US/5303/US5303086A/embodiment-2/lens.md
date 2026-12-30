# Zoom lens for measuring light in a photo printer, with a close-up lens, f/1.81 to 2.1

- lens: US5303086A/embodiment-2
- source: US5303086A
- example: Table 5 in text.md
- type: zoom lens for photo printing
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: -111.54 to 75.866
- f_number: 1.81 to 2.1
- magnification: -1/14.3 to -1/2.5
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens for photo printing by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens with
close-up lens". It has 18 elements with spherical surfaces only. The focal length is -111.54 to
75.866 mm at f/1.81 to 2.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The text says d line. The values are those of the e line (546.1 nm) of known glasses (1.48915 /
  70.2, 1.81264 / 25.4), so they are used at that wavelength. The Abbe numbers are those of the d
  line.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 6. No expected value depends on it.
- Aperture: see the table.
- Field: image heights up to 48.83.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d5 | d10 | d15 | d17 | d33 | F-number |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.88 | 144.2 | 14.65 | 1.25 | 29.36 | 4.39 | 15.65412 | 1.81 |
| 2 | 75.866 | 143.74 | 1 | 18.32 | 9.1 | 7.58 | 15.66409 | 2.1 |
| 3 | -111.54 | 143.91 | 1 | 30.86 | 2.85 | 1.29 | 15.65857 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -512.82 | 4.5 | 1.59143 / 61.2 | element 1 |
| 2 | -152.32 | 0.19 | air |  |
| 3 | 227.06 | 7.49 | 1.59143 / 61.2 | element 2 |
| 4 | -114.29 | 3.59 | 1.79191 / 25.7 | element 3 |
| 5 | -251.22 | d5 | air |  |
| 6 | 103.56 | 1.78 | 1.79191 / 25.7 | element 4 |
| 7 | 48.17 | 9 | 1.59143 / 61.2 | element 5 |
| 8 | -130.9 | 0.1 | air |  |
| 9 | 37.244 | 5 | 1.59143 / 61.2 | element 6 |
| 10 | 76.046 | d10 | air |  |
| 11 | 102.56 | 0.82 | 1.72341 / 50.3 | element 7 |
| 12 | 17.996 | 4.95 | air |  |
| 13 | -22.222 | 0.82 | 1.72341 / 50.3 | element 8 |
| 14 | 19.881 | 3.87 | 1.81262 / 25.5 | element 9 |
| 15 | -243.36 | d15 | air |  |
| 16 | -33.898 | 0.82 | 1.72794 / 38 | element 10 |
| 17 | -342.06 | d17 | air |  |
| 18 | 78.431 | 5.54 | 1.69416 / 31.1 | element 11 |
| 19 | -37.645 | 3.55 | air |  |
| 20 | -126.58 | 4.65 | 1.62509 / 53.1 | element 12 |
| 21 | -56.735 | 2.19 | air |  |
| 22 | -17.794 | 2.9 | 1.72794 / 38 | element 13 |
| 23 | -34.722 | 11 | air |  |
| 24 | infinity | 5 | 1.64128 / 55.5 | element 14 |
| 25 | -35.842 | 2.04 | air |  |
| 26 | -125.79 | 1.29 | 1.81264 / 25.5 | element 15 |
| 27 | 38.615 | 0.99 | air |  |
| 28 | 71.429 | 6.2 | 1.59143 / 61.2 | element 16 |
| 29 | -38.95 | 0.1 | air |  |
| 30 | 28.09 | 4 | 1.59143 / 61.2 | element 17 |
| 31 | -209.81 | 5 | air |  |
| 32 | infinity | 21 | 1.51825 / 64.1 | element 18 |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.88 | mm | 0.0675 | printed | Table 5 in text.md |
| fg_1 | focal length of a group | surfaces 1 to 5 alone | 149.3 | mm | 0.06 | printed | the text behind the lens table |
| fg_2 | focal length of a group | surfaces 6 to 10 alone | 61.15 | mm | 0.06 | printed | the text behind the lens table |
| fg_3 | focal length of a group | surfaces 11 to 15 alone | -16.4 | mm | 0.06 | printed | the text behind the lens table |
| fg_4 | focal length of a group | surfaces 16 to 17 alone | -51.75 | mm | 0.06 | printed | the text behind the lens table |
| fg_5 | focal length of a group | surfaces 18 to 31 alone | 32.46 | mm | 0.06 | printed | the text behind the lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnifications but not the object distances. They are calculated here from
  the table. The image then stays at the same place at all positions.
- The first position is without the prism in front of the lens, the others with it (space d5
  changes). The prism itself has no numbers in the text and is left out, so the object distances of
  positions 2 and 3 are those in air.
- Negative focal lengths are right: at the largest magnification the lens images only with a near
  object.
- The focal lengths of positions 2 and 3 are printed as 74.50 and -113.29 mm; the table gives 75.87
  and -111.54 mm. The first focal length, the focal lengths of all five groups and the constant
  place of the image fit, so the table is taken as right and these two values are not compared.
- The printed effective F-number is 2.0 at any magnification.
- The third F-number is printed as "--", because the focal length is negative there.
- The table was read by an AI from the text of the patent and traced before it was taken.
