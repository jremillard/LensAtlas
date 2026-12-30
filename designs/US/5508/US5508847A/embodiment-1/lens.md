# Zoom lens, 13 elements, 76.5 to 292 mm, f/4.61 to 5.69

- lens: US5508847A/embodiment-1
- source: US5508847A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 76.5 to 292
- f_number: 4.61 to 5.69
- half_field_deg: 16.52 to 4.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Telephoto zoom lens for 35 mm photos". It has 13
elements with spherical surfaces only. The focal length is 76.5 to 292 mm at f/4.61 to 5.69, with a
half field of 16.52 to 4.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d8 | d11 | d18 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 76.5 | 4.61 | 16.52 | 1.7915 | 3.5488 | 46.3521 | 34.913 | 38.3281 |
| 2 | 150 | not given | not given | 27.3961 | 19.7091 | 15.6734 | 23.8268 | 63.9327 |
| 3 | 292 | 5.69 | 4.05 | 62.8201 | 19.3674 | 3.7959 | 0.622 | 99.3567 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 284.843 | 1.8 | 1.80454 / 39.6 | element 1 |
| 2 | 66.244 | 7.3 | 1.49782 / 82.6 | element 2 |
| 3 | -506.222 | 0.2 | air |  |
| 4 | 75.029 | 7 | 1.51823 / 59 | element 3 |
| 5 | -327.593 | d5 | air |  |
| 6 | -101.06 | 1.6 | 1.54814 / 45.9 | element 4 |
| 7 | 22.847 | 4.3 | 1.6727 / 32.2 | element 5 |
| 8 | 93.254 | d8 | air |  |
| 9 | -45.767 | 1.5 | 1.79631 / 40.9 | element 6 |
| 10 | 52.841 | 3.5 | 1.64831 / 33.7 | element 7 |
| 11 | -52.363 | d11 | air |  |
| 12 | 125.53 | 1.8 | 1.86074 / 23 | element 8 |
| 13 | 51.372 | 4.5 | air |  |
| 14 | 119.505 | 2.5 | 1.64 / 60 | element 9 |
| 15 | -105.952 | 0.5 | air |  |
| 16 | 49.85 | 4.5 | 1.6228 / 57 | element 10 |
| 17 | -33.059 | 1.3 | 1.65128 / 38.2 | element 11 |
| 18 | -100.053 | d18 | air |  |
| 19 | 186.308 | 3 | 1.80458 / 25.5 | element 12 |
| 20 | -44.327 | 1.4 | 1.80454 / 39.6 | element 13 |
| 21 | 37.341 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.5 | mm | 0.306 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.3281 | mm | 0.459 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 63.9327 | mm | 0.9 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 99.3567 | mm | 1.752 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the aperture stop S between the third and the fourth lens group, near the
  fourth, which begins with surface 12. The distance is not printed.
- **Leading digits of seven radii are lost in the text of the patent** (radius 1: 84.843, 2: 6.244,
  4: 5.029, 7: 2.847, 8: 3.254, 10: 2.841, 13: 1.372). They were found by trying all tens and
  hundreds: only the numbers in the table here give the printed focal lengths of the four groups
  (conditions 1, 5, 6 and 7), and with them the three focal lengths and the three back focal lengths
  of the zoom follow to 0.01 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
