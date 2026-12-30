# Close-up attachment on a 100 mm telephoto lens, 1.2 to 2.18 times life size

- lens: US5216546A/example-4
- source: US5216546A
- example: Example 4 in text.md
- type: close-up lens on a telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 51.061 to 65.648
- f_number: 4
- magnification: -1.2 to -2.18
- wavelength_um: 0.5876
- reading: AI

## Description

An attachment lens for close-up photography by Asahi Kogaku Kogyo Kabushiki Kaisha, screwed to the
front of a telephoto lens of 100 mm. Together they form pictures larger than life, up to 2.18 times.
The patent's title is "Attachment lens system for close-up photography".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 17. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | d16 | d22 |
|---|---|---|---|---|
| 1 | 65.648 | 101.6 | 2.5 | 45.51 |
| 2 | 51.061 | 63.7 | 48.008 | 45.51 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63 | 6.211 | 1.6583 / 57.3 | element 1 |
| 2 | -159.486 | 0.2 | air |  |
| 3 | 36.658 | 11.137 | 1.64 / 60.1 | element 2 |
| 4 | -46.599 | 2 | 1.70154 / 41.2 | element 3 |
| 5 | 27.45 | 20 | air |  |
| 6 | 64.764 | 4.3 | 1.7859 / 44.2 | element 4 |
| 7 | 473.491 | 4.77 | air |  |
| 8 | 31.18 | 4.8 | 1.8061 / 40.9 | element 5 |
| 9 | 75.635 | 1.8 | air |  |
| 10 | 152.788 | 1.5 | 1.80518 / 25.4 | element 6 |
| 11 | 25.817 | 11.67 | air |  |
| 12 | -24.386 | 1.8 | 1.74 / 28.3 | element 7 |
| 13 | -83.74 | 4.5 | 1.8061 / 40.9 | element 8 |
| 14 | -32.411 | 0.15 | air |  |
| 15 | 250.715 | 4.6 | 1.72 / 42 | element 9 |
| 16 | -54.589 | d16 | air |  |
| 17 | -906.318 | 3.7 | 1.80518 / 25.4 | element 10 |
| 18 | -67.189 | 5.36 | air |  |
| 19 | -51.897 | 1.5 | 1.8061 / 40.9 | element 11 |
| 20 | 47.12 | 10.2 | air |  |
| 21 | 50.044 | 5.43 | 1.51633 / 64.1 | element 12 |
| 22 | -466.238 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface | position 1 | 45.51 | mm | 0.1 | printed | Example 4 in text.md |
| fa | focal length of the attachment lens | surfaces 1 to 5 alone | 83.46 | mm | 0.3 | printed | Example 4 |
| m_1 | magnification | position 1 | -1.2 |  | 0.006 | printed | Example 4 |
| m_2 | magnification | position 2 | -2.18 |  | 0.006 | printed | Example 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 5 are the attachment lens, the others the telephoto lens (example 1 of the Japanese
  application 62-227111) that all six examples share. Its own focal length is 100.2 mm printed,
  100.07 mm from the table.
- d16 is printed as 2.50 to 47.58 mm for all examples. With 47.58 mm the picture would lie about 1
  to 2 mm behind the printed place (45.51 mm). Used here: 48.008 mm, for which the picture stays in
  place; the printed magnification then follows.
- The Abbe number of the third lens is printed as 4.12. Used here: 41.2.
- The table was read by an AI from the text of the patent and traced before it was taken.
