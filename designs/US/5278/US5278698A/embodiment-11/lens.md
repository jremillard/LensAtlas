# Projection zoom lens, 7 elements, 80 to 120 mm, f/5.6 to 6.82

- lens: US5278698A/embodiment-11
- source: US5278698A
- example: Embodiment 11 (Tables 15 and 16) in text.md
- type: projection zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 80 to 120
- f_number: 5.6 to 6.82
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Magnifying projecting
lens". It has 7 elements with spherical surfaces only. The focal length is 80 to 120 mm at f/5.6 to
6.82. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d6 | d15 |
|---|---|---|---|---|
| 1 | 80 | 5.6 | 54.089 | 170.14 |
| 2 | 100 | not given | 21.769 | 192.1 |
| 3 | 120 | 6.82 | 0.114 | 214.147 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -262.771 | 3 | 1.65844 / 50.9 | element 1 |
| 2 | 108.789 | 49.142 | air |  |
| 3 | -55.13 | 3 | 1.65844 / 50.9 | element 2 |
| 4 | -818.808 | 7 | air |  |
| 5 | -800.733 | 5.048 | 1.62004 / 36.3 | element 3 |
| 6 | -64.785 | d6 | air |  |
| 7 | infinity | 45 | air | stop |
| 8 | 138.327 | 4.636 | 1.51633 / 64.1 | element 4 |
| 9 | -285.542 | 0 | air |  |
| 10 | 43.672 | 5.443 | 1.62004 / 36.3 | element 5 |
| 11 | 142.926 | 11.074 | air |  |
| 12 | 5244.396 | 2.5 | 1.80518 / 25.4 | element 6 |
| 13 | 44.366 | 8 | air |  |
| 14 | 135.602 | 7.5 | 1.51633 / 64.1 | element 7 |
| 15 | -109.805 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.32 | printed | Embodiment 11 (Tables 15 and 16) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 170.14 | mm | 0.02 | printed | Embodiment 11 (Tables 15 and 16) in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | Embodiment 11 (Tables 15 and 16) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 192.1 | mm | 0.02 | printed | Embodiment 11 (Tables 15 and 16) in text.md |
| f_3 | focal length | position 3 | 120 | mm | 0.48 | printed | Embodiment 11 (Tables 15 and 16) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 214.147 | mm | 0.02 | printed | Embodiment 11 (Tables 15 and 16) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies d0 = 84.153 in front of the last surface, as printed; that is 45 in front of the
  third lens group. Here it is surface 7, so the surfaces behind it have a number one higher than in
  the patent, and the printed space d6 is d6 + 45.
- Close objects: for a screen 4.25 m and 2.25 m away the patent prints the space between the second
  and the third group (d6 + 45): 102.054 and 105.065 for f = 80, 69.726 and 72.713 for f = 100,
  48.072 and 51.06 for f = 120. If the 4.25 m and 2.25 m are counted from the picture that is
  projected, all six images fall on the printed place to 0.001 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
