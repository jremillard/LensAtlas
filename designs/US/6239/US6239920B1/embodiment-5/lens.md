# Zoom lens, 9 elements, 4.8 to 13 mm, f/5.3

- lens: US6239920B1/embodiment-5
- source: US6239920B1
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 13
- f_number: 5.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 4.8 to 13 mm at f/5.3. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d11 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 5.3 | 1.501 | 9.342 | 4.497 | 1.009 | 6.726841 |
| 2 | 8.9 | 5.3 | 5.955 | 4.884 | 2.229 | 3.277 | 6.679243 |
| 3 | 13 | 5.3 | 8.169 | 2.674 | 0.8 | 4.706 | 6.631989 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.284 | 0.9913 | 1.81263 / 25.46 | element 1 |
| 2 | 18.467 | 1.849 | air |  |
| 3 | 41.628 | 3.298 | 1.62555 / 58.12 | element 2 |
| 4 | -64.171 | 0.2 | air |  |
| 5 | 14.884 | 2.889 | 1.77621 / 49.62 | element 3 |
| 6 | 49.574 | d6 | air |  |
| 7 | 56.945 | 0.718 | 1.8393 / 37.34 | element 4 |
| 8 | 4.646 | 2.361 | air |  |
| 9 | -11.77 | 0.733 | 1.69975 / 56.47 | element 5 |
| 10 | 8.889 | 2.497 | 1.85505 / 23.78 | element 6 |
| 11 | -105.857 | d11 | air |  |
| 12 | infinity | 1.68 | air | stop |
| 13 | 22.418 | 2.125 | 1.74794 / 44.9 | element 7 |
| 14 | -21.124 | d14 | air |  |
| 15 | 12.302 | 1.116 | 1.85505 / 23.78 | element 8 |
| 16 | 5.039 | 3.651 | 1.62555 / 58.12 | element 9 |
| 17 | -18.44 | d17 | air |  |
| 18 | infinity | 4.21 | 1.51872 / 64.2 | filter |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.079 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 8.9 | mm | 0.068 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 13 | mm | 0.21 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths are printed with one decimal; the table gives values up to 1.6 % longer, as in
  the other embodiments.
- The table was read by an AI from the text of the patent and traced before it was taken.
