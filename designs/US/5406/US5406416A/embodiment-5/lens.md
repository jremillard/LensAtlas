# Zoom lens, 11 elements, 28.8 to 83 mm, f/4 to 8.2

- lens: US5406416A/embodiment-5
- source: US5406416A
- example: Embodiment 5, table 5 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 83
- f_number: 4 to 8.2
- half_field_deg: 37.5 to 14.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Wideangle-range-covering zoom lens". It has 11
elements with spherical surfaces only. The focal length is 28.8 to 83 mm at f/4 to 8.2, with a half
field of 37.5 to 14.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4 | 37.5 | 13.1479 | 0.8511 | 11.4567 | 9.1226 |
| 2 | 50 | 5.9 | 23.2 | 7.6479 | 6.3511 | 4.053 | 28.0754 |
| 3 | 83 | 8.2 | 14.45 | 1.1479 | 12.8511 | 0.5345 | 49.7131 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.1891 | 1.5 | 1.6968 / 55.6 | element 1 |
| 2 | 13.0801 | 4.5 | air |  |
| 3 | 15.6988 | 3 | 1.80518 / 25.35 | element 2 |
| 4 | 18.9336 | d4 | air |  |
| 5 | 21.7135 | 2.3 | 1.65844 / 50.84 | element 3 |
| 6 | 68.6147 | 0.1 | air |  |
| 7 | 14.4899 | 2.2 | 1.6228 / 57.03 | element 4 |
| 8 | 21.7186 | 1.1 | air |  |
| 9 | -3038.8263 | 1 | 1.80518 / 25.35 | element 5 |
| 10 | 20.0592 | 1 | air |  |
| 11 | 547.9474 | 2.1 | 1.6968 / 55.6 | element 6 |
| 12 | -24.5654 | d12 | air |  |
| 13 | infinity | 2.1 | air | stop |
| 14 | 131.2018 | 3.3 | 1.56883 / 56.05 | element 7 |
| 15 | -10.0662 | 1 | 1.806 / 40.62 | element 8 |
| 16 | -16.2873 | 1.4 | air |  |
| 17 | -7.1404 | 1.6 | 1.74443 / 49.52 | element 9 |
| 18 | -7.951 | d18 | air |  |
| 19 | -25.4488 | 2 | 1.80518 / 25.35 | element 10 |
| 20 | -16.4397 | 3 | air |  |
| 21 | -15.6213 | 1.2 | 1.84042 / 43.35 | element 11 |
| 22 | -3799.8198 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 5, table 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.1226 | mm | 0.1728 | printed | Embodiment 5, table 5 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 5, table 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 28.0754 | mm | 0.3 | printed | Embodiment 5, table 5 in text.md |
| f_3 | focal length | position 3 | 83 | mm | 0.332 | printed | Embodiment 5, table 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 49.7131 | mm | 0.498 | printed | Embodiment 5, table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the space d18 at the short focal length is printed as 13.1479, a copy of the
  space d4 above it. 11.4567 gives both the printed focal length and the printed image distance.
- The spacing table heads the long setting with 87.0; the head of the table says 83.0, which is
  right (the lens gives 82.999).
- The patent counts two surfaces as number 8; here the numbers behind the first of them are one
  higher.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.014 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
