# Zoom lens, 9 elements, 1 to 1.925 mm

- lens: US4367927A/embodiment
- source: US4367927A
- example: Embodiment in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.925
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 1 to 1.925 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | d7 | d19 |
|---|---|---|---|---|
| 1 | 1 | 0.722 | 0.655 | 1.164148 |
| 2 | 1.384 | 0.183 | 0.454 | 1.397163 |
| 3 | 1.925 | 0.042 | 0.052 | 1.726362 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.865 | 0.05 | 1.6583 | element 1 |
| 2 | 0.701 | 0.361 | air |  |
| 3 | -5.148 | 0.056 | 1.7725 | element 2 |
| 4 | 1.741 | 0.005 | air |  |
| 5 | 1.139 | 0.183 | 1.66998 | element 3 |
| 6 | -8.879 | d6 | air |  |
| 7 | infinity | d7 | air |  |
| 8 | 2.234 | 0.083 | 1.6516 | element 4 |
| 9 | -5.963 | 0.004 | air |  |
| 10 | 1.035 | 0.083 | 1.618 | element 5 |
| 11 | 5.723 | 0.056 | air |  |
| 12 | infinity | 0.014 | air | stop |
| 13 | 0.736 | 0.167 | 1.58913 | element 6 |
| 14 | -1.598 | 0.042 | 1.5927 | element 7 |
| 15 | 0.807 | 0.139 | air |  |
| 16 | -2.193 | 0.042 | 1.7495 | element 8 |
| 17 | 0.674 | 0.072 | air |  |
| 18 | 2.81 | 0.083 | 1.60342 | element 9 |
| 19 | -0.8522 | d19 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment in text.md |
| f_2 | focal length | position 2 | 1.384 | mm | 0.00554 | printed | Embodiment in text.md |
| f_3 | focal length | position 3 | 1.925 | mm | 0.0077 | printed | Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius r_19 is printed as -8.522, also in claim 2. Used here: -0.8522. With it the three focal
  lengths are 0.998, 1.381 and 1.921 (printed 1, 1.384, 1.925); with the printed number the lens has
  no such focal lengths (3.87, 12.6, -19.2). It is the only change of one digit, sign or point in
  the rear group that does this.
- Surface 7 is the flare stop, which moves on its own while zooming. Its diameter is 0.661. Surface
  12 is the aperture stop.
- The table of the spaces names d_5 where it means d_6.
- All lengths are for a shortest focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
