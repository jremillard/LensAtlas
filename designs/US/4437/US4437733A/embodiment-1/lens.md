# Zoom lens, 15 elements, 11.5 to 69 mm, f/1.2

- lens: US4437733A/embodiment-1
- source: US4437733A
- example: First Embodiment in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.5 to 69
- f_number: 1.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 11.5 to 69 mm at f/1.2. The table gives 3 positions.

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

| position | focal length | F-number | d5 | d10 | d12 | d26 |
|---|---|---|---|---|---|---|
| 1 | 11.5 | 1.2 | 1.96 | 32.71 | 3.42 | 16.54 |
| 2 | 28 | 1.2 | 20.04 | 12.06 | 5.99 | 16.54 |
| 3 | 69 | 1.2 | 31.05 | 4 | 3.05 | 16.54 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.283 | 1.3 | 1.80518 / 25.5 | element 1 |
| 2 | 41.208 | 11.7 | 1.713 / 53.9 | element 2 |
| 3 | -395.394 | 0.1 | air |  |
| 4 | 42.755 | 5.7 | 1.5168 / 64.2 | element 3 |
| 5 | 92.175 | d5 | air |  |
| 6 | 122.416 | 1 | 1.74443 / 49.4 | element 4 |
| 7 | 15.859 | 6.5 | air |  |
| 8 | -20.06 | 1 | 1.60311 / 60.7 | element 5 |
| 9 | 22.337 | 3.5 | 1.80518 / 25.5 | element 6 |
| 10 | -6704.737 | d10 | air |  |
| 11 | -21.619 | 1 | 1.60311 / 60.7 | element 7 |
| 12 | -189.609 | d12 | air |  |
| 13 | -42.947 | 3.9 | 1.713 / 53.9 | element 8 |
| 14 | -22.593 | 0.1 | air |  |
| 15 | 158.92 | 9 | 1.56384 / 60.8 | element 9 |
| 16 | -21.084 | 1 | 1.74 / 28.2 | element 10 |
| 17 | -46.347 | 0.2 | air |  |
| 18 | 44.489 | 3.8 | 1.74 / 44.9 | element 11 |
| 19 | 362.562 | 1.8 | air |  |
| 20 | infinity | 10 | 1.57501 / 41.3 | element 12 |
| 21 | infinity | 25.1 | air |  |
| 22 | 144.303 | 1 | 1.74 / 28.2 | element 13 |
| 23 | 17.591 | 6 | 1.56384 / 60.8 | element 14 |
| 24 | -52.016 | 0.2 | air |  |
| 25 | 19.77 | 4 | 1.5168 / 64.2 | element 15 |
| 26 | 136.874 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.5 | mm | 0.247 | printed | First Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 16.54 | mm | 0.15 | printed | First Embodiment in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.033 | printed | First Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 16.54 | mm | 0.15 | printed | First Embodiment in text.md |
| f_3 | focal length | position 3 | 69 | mm | 2.14 | printed | First Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 16.54 | mm | 0.15 | printed | First Embodiment in text.md |
| fg1 | focal length of group 1, surfaces 1 to 5 |  | 63.3 | mm | 0.06 | printed | First Embodiment in text.md |
| fg2 | focal length of group 2, surfaces 6 to 10 |  | -15 | mm | 0.06 | printed | First Embodiment in text.md |
| fg3 | focal length of group 3, surfaces 11 to 12 |  | -40.5 | mm | 0.06 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space d_12 at 28 mm is printed as 6.99. Used here: 5.99. With it the three spaces add up to
  38.09 as at the two ends (38.09 and 38.10), the focal length is 28.03 and the image stays in one
  place; with 6.99 they are 27.45 and the image is 1.1 mm off.
- The printed focal lengths are nominal: the table gives 11.74, 28.03, 66.96 (printed 11.5, 28, 69)
  and one image distance at all three positions.
- The plane block of glass is the prism that splits off the light for the finder.
- The table was read by an AI from the text of the patent and traced before it was taken.
