# Zoom lens, 11 elements, 1 to 11.41 mm, f/1.85 to 1.92

- lens: US5583699A/embodiment-2
- source: US5583699A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.41
- f_number: 1.85 to 1.92
- half_field_deg: 33.15 to 3.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear-focus zoom lens system". It has 11
elements with spherical surfaces only. The focal length is 1 to 11.41 mm at f/1.85 to 1.92, with a
half field of 33.15 to 3.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 33.15 | 0.19 | 6.45 | 1.94 | 1.02 | 0.8723245 |
| 2 | 2.03 | not given | not given | 2.63 | 4.01 | 1.49 | 1.47 | 0.8713828 |
| 3 | 11.41 | 1.92 | 3.3 | 6 | 0.65 | 1.41 | 1.54 | 0.8724404 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.8564 | 0.3061 | 1.84666 / 23.8 | element 1 |
| 2 | 7.2757 | 2.061 | 1.51633 / 64.2 | element 2 |
| 3 | -58.298 | 0.0408 | air |  |
| 4 | 6.2666 | 1.1215 | 1.6968 / 55.5 | element 3 |
| 5 | 16.719 | d5 | air |  |
| 6 | 17.3934 | 0.1633 | 1.7725 / 49.6 | element 4 |
| 7 | 1.6562 | 0.8526 | air |  |
| 8 | -5.6964 | 0.1429 | 1.6968 / 55.5 | element 5 |
| 9 | 2.765 | 0.2205 | air |  |
| 10 | 2.9381 | 0.4612 | 1.84666 / 23.8 | element 6 |
| 11 | 13.0142 | d11 | air |  |
| 12 | infinity | 0.3673 | air | stop |
| 13 | 5.1418 | 0.6262 | 1.6968 / 55.5 | element 7 |
| 14 | -5.9596 | 0.2272 | air |  |
| 15 | -3.0337 | 0.2041 | 1.68893 / 31.1 | element 8 |
| 16 | -4.4716 | d16 | air |  |
| 17 | 6.7044 | 0.1633 | 1.78472 / 25.7 | element 9 |
| 18 | 2.1807 | 0.5904 | 1.51633 / 64.2 | element 10 |
| 19 | -8.6645 | 0.0306 | air |  |
| 20 | 3.7745 | 0.6083 | 1.51633 / 64.2 | element 11 |
| 21 | -12.8287 | d21 | air |  |
| 22 | infinity | 1.0204 | 1.51633 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 2.03 | mm | 0.00812 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 11.41 | mm | 0.0456 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Radius 11 is calculated.** It is printed as 10.4334, which leaves the three focal lengths up to
  3.4 % off. With 13.0142 all three follow within 0.05 %, and so do the two printed ratios with the
  focal length of the second group (3.41 and 5.89 in Table 1). No other single number of the table
  does this.
- All lengths are printed for a focal length of 1 at the wide end.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0017 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
