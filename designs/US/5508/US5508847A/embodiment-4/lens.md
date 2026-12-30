# Zoom lens, 13 elements, 102.5 to 292 mm, f/4.62 to 5.69

- lens: US5508847A/embodiment-4
- source: US5508847A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.5 to 292
- f_number: 4.62 to 5.69
- half_field_deg: 11.66 to 4.09
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Telephoto zoom lens for 35 mm photos". It has 13
elements with spherical surfaces only. The focal length is 102.5 to 292 mm at f/4.62 to 5.69, with a
half field of 11.66 to 4.09 degrees. The table gives 3 positions.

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
| 1 | 102.5 | 4.62 | 11.66 | 7.8656 | 9.1243 | 30.5065 | 29.499 | 38.7204 |
| 2 | 200 | not given | not given | 37.2463 | 17.6025 | 8.5766 | 13.57 | 68.101 |
| 3 | 292 | 5.69 | 4.09 | 58.5971 | 12.2821 | 5.7116 | 0.4045 | 89.4519 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 244.826 | 2 | 1.80218 / 44.7 | element 1 |
| 2 | 60.389 | 7.5 | 1.49782 / 82.6 | element 2 |
| 3 | -477.858 | 0.2 | air |  |
| 4 | 64.724 | 7.2 | 1.5186 / 69.9 | element 3 |
| 5 | -515.076 | d5 | air |  |
| 6 | -1586.105 | 2 | 1.75692 / 31.6 | element 4 |
| 7 | 23.033 | 3.6 | 1.80458 / 25.5 | element 5 |
| 8 | 105.851 | d8 | air |  |
| 9 | -39.172 | 2 | 1.77279 / 49.4 | element 6 |
| 10 | -112.696 | 2.3 | 1.80458 / 25.5 | element 7 |
| 11 | -58.945 | d11 | air |  |
| 12 | 55.181 | 2.5 | 1.86074 / 23 | element 8 |
| 13 | 31.581 | 3 | air |  |
| 14 | 386.036 | 4 | 1.5186 / 69.9 | element 9 |
| 15 | -104.239 | 0.5 | air |  |
| 16 | 37.534 | 4.8 | 1.56384 / 60.7 | element 10 |
| 17 | -33.568 | 1.5 | 1.6727 / 32.2 | element 11 |
| 18 | -51.35 | d18 | air |  |
| 19 | 1121.194 | 2.5 | 1.80458 / 25.5 | element 12 |
| 20 | -39.387 | 1.8 | 1.80411 / 46.5 | element 13 |
| 21 | 34.827 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.5 | mm | 0.41 | printed | Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.7204 | mm | 0.615 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 68.101 | mm | 1.2 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 89.4519 | mm | 1.752 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the aperture stop S between the third and the fourth lens group, near the
  fourth, which begins with surface 12. The distance is not printed.
- **Leading digits are lost in the text of the patent:** the radius of surface 19 is printed as
  1.194. All tens and hundreds were tried; only 1121.194 gives the three focal lengths and the three
  back focal lengths to about 0.01 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
