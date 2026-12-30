# Close-up attachment on a 100 mm telephoto lens, 1.057 to 2.088 times life size

- lens: US5216546A/example-6
- source: US5216546A
- example: Example 6 in text.md
- type: close-up lens on a telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 51.042 to 66.655
- f_number: 4
- magnification: -1.057 to -2.088
- wavelength_um: 0.5876
- reading: AI

## Description

An attachment lens for close-up photography by Asahi Kogaku Kogyo Kabushiki Kaisha, screwed to the
front of a telephoto lens of 100 mm. Together they form pictures larger than life, up to 2.088
times. The patent's title is "Attachment lens system for close-up photography".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 18. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | d17 | d23 |
|---|---|---|---|---|
| 1 | 66.655 | 109.1 | 2.5 | 45.51 |
| 2 | 51.042 | 63.7 | 48.578 | 45.51 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.39 | 4.38 | 1.6425 / 58.4 | element 1 |
| 2 | -369.102 | 0.2 | air |  |
| 3 | 36.993 | 7.43 | 1.6968 / 56.5 | element 2 |
| 4 | -835.347 | 0.98 | air |  |
| 5 | -290.874 | 2 | 1.5927 / 35.3 | element 3 |
| 6 | 27.082 | 20 | air |  |
| 7 | 64.764 | 4.3 | 1.7859 / 44.2 | element 4 |
| 8 | 473.491 | 4.77 | air |  |
| 9 | 31.18 | 4.8 | 1.8061 / 40.9 | element 5 |
| 10 | 75.635 | 1.8 | air |  |
| 11 | 152.788 | 1.5 | 1.80518 / 25.4 | element 6 |
| 12 | 25.817 | 11.67 | air |  |
| 13 | -24.386 | 1.8 | 1.74 / 28.3 | element 7 |
| 14 | -83.74 | 4.5 | 1.8061 / 40.9 | element 8 |
| 15 | -32.411 | 0.15 | air |  |
| 16 | 250.715 | 4.6 | 1.72 / 42 | element 9 |
| 17 | -54.589 | d17 | air |  |
| 18 | -906.318 | 3.7 | 1.80518 / 25.4 | element 10 |
| 19 | -67.189 | 5.36 | air |  |
| 20 | -51.897 | 1.5 | 1.8061 / 40.9 | element 11 |
| 21 | 47.12 | 10.2 | air |  |
| 22 | 50.044 | 5.43 | 1.51633 / 64.1 | element 12 |
| 23 | -466.238 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface | position 1 | 45.51 | mm | 0.1 | printed | Example 6 in text.md |
| fa | focal length of the attachment lens | surfaces 1 to 6 alone | 94.83 | mm | 0.3 | printed | Example 6 |
| m_1 | magnification | position 1 | -1.057 |  | 0.006 | printed | Example 6 |
| m_2 | magnification | position 2 | -2.088 |  | 0.006 | printed | Example 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 6 are the attachment lens, the others the telephoto lens (example 1 of the Japanese
  application 62-227111) that all six examples share. Its own focal length is 100.2 mm printed,
  100.07 mm from the table.
- d17 is printed as 2.50 to 47.58 mm for all examples. With 47.58 mm the picture would lie about 1
  to 2 mm behind the printed place (45.51 mm). Used here: 48.578 mm, for which the picture stays in
  place; the printed magnification then follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
