# Zoom lens, 23 elements, 24 to 275 mm, f/1.8 to 2.7

- lens: US4765722A/embodiment-2
- source: US4765722A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 24 to 275
- f_number: 1.8 to 2.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Zoom lens". It has 23 elements with spherical
surfaces only. The focal length is 24 to 275 mm at f/1.8 to 2.7. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 19. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d15 | d18 | d29 | d40 |
|---|---|---|---|---|---|---|---|
| 1 | 24 | 1.8 | 0.56 | 121 | 2.27 | 45.08 | 15.46585 |
| 2 | 50 | not given | 51.4 | 60.31 | 12.12 | 45.08 | 15.72595 |
| 3 | 120 | not given | 91.05 | 9.25 | 23.53 | 49.55 | 11.45905 |
| 4 | 275 | 2.7 | 114.36 | 7.39 | 2.08 | 45.08 | 15.51576 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 206.936 | 4.5 | 1.80454 / 39.59 | element 1 |
| 2 | 118.413 | 4 | air |  |
| 3 | 118.361 | 20 | 1.49782 / 82.28 | element 2 |
| 4 | -202.417 | 4.5 | 1.80454 / 39.59 | element 3 |
| 5 | -336.044 | 0.2 | air |  |
| 6 | 139.484 | 11.5 | 1.49782 / 82.28 | element 4 |
| 7 | 1028.233 | d7 | air |  |
| 8 | 76.219 | 3.5 | 1.713 / 53.97 | element 5 |
| 9 | 49.804 | 6.4 | air |  |
| 10 | -265.398 | 5.5 | 1.62004 / 36.34 | element 6 |
| 11 | -52.105 | 1.8 | 1.59319 / 67.87 | element 7 |
| 12 | 104.322 | 6.5 | air |  |
| 13 | -53.883 | 1.8 | 1.59319 / 67.87 | element 8 |
| 14 | 50.678 | 5.5 | 1.72825 / 28.34 | element 9 |
| 15 | 174.235 | d15 | air |  |
| 16 | -73.17 | 2.2 | 1.79668 / 45.52 | element 10 |
| 17 | 99.202 | 5.5 | 1.7847 / 26.07 | element 11 |
| 18 | -358.046 | d18 | air |  |
| 19 | -396.866 | 2.6 | 1.78797 / 47.53 | element 12 |
| 20 | 280.141 | 10 | 1.49782 / 82.28 | element 13 |
| 21 | -64.951 | 0.2 | air |  |
| 22 | 306.126 | 7.8 | 1.49782 / 82.28 | element 14 |
| 23 | -128.834 | 0.2 | air |  |
| 24 | 104.408 | 7.4 | 1.49782 / 82.28 | element 15 |
| 25 | -507.418 | 0.2 | air |  |
| 26 | 49.839 | 9.7 | 1.44679 / 91.18 | element 16 |
| 27 | -636.197 | 12.751 | air |  |
| 28 | -174.832 | 2.4 | 1.86994 / 39.78 | element 17 |
| 29 | 57.492 | d29 | air |  |
| 30 | -38.368 | 6.669 | 1.5168 / 64.12 | element 18 |
| 31 | -38.785 | 0.2 | air |  |
| 32 | 152.24 | 2.5 | 1.713 / 53.97 | element 19 |
| 33 | 52.895 | 2.3 | air |  |
| 34 | 54.069 | 9 | 1.49782 / 82.28 | element 20 |
| 35 | -72.922 | 0.2 | air |  |
| 36 | 80.42 | 8.5 | 1.49782 / 82.28 | element 21 |
| 37 | -52.472 | 2.5 | 1.62041 / 60.29 | element 22 |
| 38 | -319.412 | 5 | air |  |
| 39 | infinity | 69 | 1.60881 / 59 | element 23 |
| 40 | infinity | d40 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24 | mm | 0.096 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 120 | mm | 0.48 | printed | Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 275 | mm | 1.1 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says only that the stop usually lies between the third and the fourth group. Surface 19,
  the front of the fourth group, is used here.
- The 69 mm of glass at the end (surfaces 39 and 40) stand for the color-separating prism and
  filters of the television camera, as the text says.
- The printed focal lengths are rounded to whole numbers. f_1 is printed as 24 and calculated as
  24.3 mm, f_4 is printed as 275 and calculated as 274.1 mm.
- The F-number is 1.8 at the short end and 2.7 at the long end; those between are not printed.
- The stop is not in the table.
- The image distance is not printed. The calculated image stays in the same place to 0.5 mm at all
  four positions; in embodiment 1 it does to 0.03 mm, so one number of the third group (surfaces 16
  to 18) may be slightly misprinted.
- The space behind surface 7 is called d_9 in the table of the zoom positions.
- The index of surface 30 is printed as 1.15168 with the Abbe number 64.12. That is a misprint of
  1.51680 (borosilicate crown): with 1.15168 the focal lengths are 7 percent off and the image is
  not sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
