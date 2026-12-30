# Zoom lens, 14 elements, 10.5 to 105 mm, f/1.6

- lens: US4437733A/embodiment-4
- source: US4437733A
- example: Fourth Embodiment in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.5 to 105
- f_number: 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 10.5 to 105 mm at f/1.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d10 | d12 | d24 |
|---|---|---|---|---|---|---|
| 1 | 10.5 | 1.6 | 0.96 | 50.07 | 5.12 | 13.45 |
| 2 | 33 | 1.6 | 30.8 | 15.74 | 9.61 | 13.45 |
| 3 | 105 | 1.6 | 46.55 | 4.48 | 5.12 | 13.45 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.177 | 1.3 | 1.80518 / 25.5 | element 1 |
| 2 | 53.212 | 12.5 | 1.6516 / 58.5 | element 2 |
| 3 | -799.589 | 0.1 | air |  |
| 4 | 55.667 | 7 | 1.5186 / 70.1 | element 3 |
| 5 | 172.998 | d5 | air |  |
| 6 | 167.781 | 1 | 1.6516 / 58.5 | element 4 |
| 7 | 16.132 | 6.1 | air |  |
| 8 | -23.692 | 1 | 1.58913 / 61.2 | element 5 |
| 9 | 18.905 | 4 | 1.72825 / 28.3 | element 6 |
| 10 | 330.951 | d10 | air |  |
| 11 | -24.955 | 1 | 1.60311 / 60.7 | element 7 |
| 12 | -349.908 | d12 | air |  |
| 13 | -211 | 3.4 | 1.74443 / 49.4 | element 8 |
| 14 | -30.53 | 0.1 | air |  |
| 15 | 66.041 | 6.8 | 1.58913 / 61.2 | element 9 |
| 16 | -24.732 | 1.1 | 1.7847 / 26.1 | element 10 |
| 17 | -83.595 | 0.1 | air |  |
| 18 | 40.841 | 2.6 | 1.713 / 53.9 | element 11 |
| 19 | 167.23 | 30 | air |  |
| 20 | 48.248 | 1 | 1.7495 / 35 | element 12 |
| 21 | 10.845 | 5 | 1.56883 / 56 | element 13 |
| 22 | -115.462 | 1 | air |  |
| 23 | 60 | 2.1 | 1.79631 / 40.8 | element 14 |
| 24 | -336.344 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.5 | mm | 0.194 | printed | Fourth Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 13.45 | mm | 0.15 | printed | Fourth Embodiment in text.md |
| f_2 | focal length | position 2 | 33 | mm | 0.039 | printed | Fourth Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 13.45 | mm | 0.15 | printed | Fourth Embodiment in text.md |
| f_3 | focal length | position 3 | 105 | mm | 3.563 | printed | Fourth Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 13.45 | mm | 0.15 | printed | Fourth Embodiment in text.md |
| fg1 | focal length of group 1, surfaces 1 to 5 |  | 80.5 | mm | 0.06 | printed | Fourth Embodiment in text.md |
| fg2 | focal length of group 2, surfaces 6 to 10 |  | -16.5 | mm | 0.06 | printed | Fourth Embodiment in text.md |
| fg3 | focal length of group 3, surfaces 11 to 12 |  | -44.6 | mm | 0.06 | printed | Fourth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths are nominal: the table gives 10.68, 32.96, 101.61 (printed 10.5, 33,
  105) and one image distance at all three positions.
- The plane block of glass is the prism that splits off the light for the finder.
- The table was read by an AI from the text of the patent and traced before it was taken.
