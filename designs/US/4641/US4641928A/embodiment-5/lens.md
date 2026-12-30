# Zoom lens, 13 elements, 70 to 210 mm, f/4

- lens: US4641928A/embodiment-5
- source: US4641928A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 70 to 210
- f_number: 4
- half_field_deg: 17.8 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kokagu K. K. from the patent "Four-group telephoto zoom lens". It has 13
elements with spherical surfaces only. The focal length is 70 to 210 mm at f/4, with a half field of
17.8 to 5.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 17. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 70 | 4 | 17.8 | 1.494 | 30.171 | 23.292 | 41.084 |
| 2 | 210 | 4 | 5.8 | 48.745 | 0.026 | 6.187 | 41.084 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.5 | 1.6 | 1.80518 / 25.36 | element 1 |
| 2 | 71 | 8.5 | 1.5168 / 64.12 | element 2 |
| 3 | -1005 | 0.1 | air |  |
| 4 | 90.5 | 6.5 | 1.5168 / 64.12 | element 3 |
| 5 | -2073.761 | d5 | air |  |
| 6 | -2601.874 | 2.8 | 1.72825 / 28.34 | element 4 |
| 7 | -70 | 1 | 1.80411 / 46.43 | element 5 |
| 8 | 49.8 | 4.2 | air |  |
| 9 | -52.746 | 1 | 1.6516 / 58.54 | element 6 |
| 10 | 40 | 3.5 | 1.80518 / 25.36 | element 7 |
| 11 | 249.655 | d11 | air |  |
| 12 | 150 | 5.5 | 1.67003 / 47.05 | element 8 |
| 13 | -29 | 1.2 | 1.80518 / 25.36 | element 9 |
| 14 | -67.507 | d14 | air |  |
| 15 | 37.5 | 5.3 | 1.6516 / 58.54 | element 10 |
| 16 | 421.165 | 1.9 | air |  |
| 17 | -1000 | 2 | 1.80518 / 25.36 | element 11 |
| 18 | 172.882 | 46.6 | air |  |
| 19 | -20.6 | 2.3 | 1.77279 / 49.44 | element 12 |
| 20 | -38.184 | 0.2 | air |  |
| 21 | 100 | 5 | 1.50137 / 56.46 | element 13 |
| 22 | -72.537 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 0.28 | printed | Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.084 | mm | 0.42 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 210 | mm | 0.84 | printed | Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.084 | mm | 1.26 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not place it. Surface 17, in the fourth lens group, is a guess: with it the
  full field gets through the lens at both ends and the image is sharp.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 208). All group
  focal lengths and the back focus are met, and the printed half angle at this end is larger than in
  Embodiments 4 and 6, which agrees with 208 mm.
- The radius of surface 16 is printed with a minus sign. With a plus sign the printed focal length
  of the front part of the last group, f_41, and all other values follow; the text has the same
  extra sign in Embodiments 4, 5 and 6.
- The radius of surface 18 is printed as 178.882. With 172.882, one digit changed, f_41 = 90.904,
  f_4 = 112.00, the focal length 70.000 and the back focus all follow to four digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
