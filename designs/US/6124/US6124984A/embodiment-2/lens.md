# Zoom lens, 8 elements, 6.15 to 17.5 mm, f/3.87 to 7

- lens: US6124984A/embodiment-2
- source: US6124984A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.15 to 17.5
- f_number: 3.87 to 7
- half_field_deg: 26.87 to 10.04
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical zoom lens system".
It has 8 elements with spherical surfaces only. The focal length is 6.15 to 17.5 mm at f/3.87 to 7,
with a half field of 26.87 to 10.04 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 6.15 | 3.87 | 26.87 | 11.041 | 1.902 | 1 |
| 2 | 12 | 5.49 | 14.13 | 3.1224 | 7.3444 | 1 |
| 3 | 17.5 | 7 | 10.04 | 0.5 | 12.45 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.2462 | 0.8 | 1.7725 / 49.62 | element 1 |
| 2 | 6.6277 | 0.95 | air |  |
| 3 | 7.1449 | 1.5 | 1.84666 / 23.83 | element 2 |
| 4 | 10.7265 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 4.516 | 1.3 | 1.6516 / 58.44 | element 3 |
| 7 | -27.594 | 0.1 | air |  |
| 8 | 4.8289 | 1.3 | 1.62041 / 60.35 | element 4 |
| 9 | 20.0406 | 0.45 | air |  |
| 10 | -7.1739 | 0.8 | 1.79504 / 28.56 | element 5 |
| 11 | 3.1693 | 1 | air |  |
| 12 | -49.2619 | 1.3 | 1.60342 / 38.02 | element 6 |
| 13 | -8.1642 | d13 | air |  |
| 14 | 20.8166 | 1.5 | 1.7725 / 49.61 | element 7 |
| 15 | -12.8199 | 0.5 | air |  |
| 16 | infinity | 3.05 | 1.5168 / 64.2 | element 8 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.15 | mm | 0.0246 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.0369 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.072 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 17.5 | mm | 0.07 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.105 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Three misprints were corrected. The index of surface 1 is printed as 1.77725; 1.7725 belongs to
  the Abbe number 49.6 (as in the last lens) and gives the printed f1 = -16.397. The index of
  surface 6 is printed as 1.61560; 1.6516 / 58.44 is the glass of the same lens in Embodiment 1. The
  radius of surface 11 is printed as 3.1393; 3.1693 gives the printed f2 = 9.641, all focal lengths
  and the back focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
