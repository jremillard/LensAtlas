# Zoom lens, 7 elements, 30.744 to 77.6 mm, f/4.04 to 5.89

- lens: US6452730B2/example-3
- source: US6452730B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 9
- object: finite
- focal_length_mm: 30.744 to 77.6
- f_number: 4.04 to 5.89
- half_field_deg: 32.4 to 15.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 7 elements with
spherical surfaces only. The focal length is 30.744 to 77.6 mm at f/4.04 to 5.89, with a half field
of 32.4 to 15.45 degrees. The table gives 9 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | magnification | object distance | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | not given | infinity | 4.04 | 32.4 | 26.39915 | 45.08073 |
| 2 | 50 | not given | infinity | not given | not given | 13.13279 | 55.44507 |
| 3 | 77.6 | not given | infinity | 5.89 | 15.45 | 0.99966 | 75.8776 |
| 4 | 34.449 | -0.03333 | 1027.7344 | not given | not given | 28.53248 | 45.08008 |
| 5 | 38.654 | -0.03333 | 1159.5785 | not given | not given | 23.14564 | 48.33359 |
| 6 | 72.081 | -0.03333 | 2207.5389 | not given | not given | 2.68254 | 74.19407 |
| 7 | 30.744 | -0.12656 | 232.1795 | not given | not given | 34.49915 | 45.07138 |
| 8 | 40.406 | -0.17578 | 232.1795 | not given | not given | 21.23279 | 55.42704 |
| 9 | 56.704 | -0.27281 | 232.1795 | not given | not given | 9.09966 | 75.83419 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.5225 | 1.6 | 1.5168 / 64.1 | element 1 |
| 2 | 15.5633 | 8 | air |  |
| 3 | infinity | 1.5 | 1.5168 / 64.1 | element 2 |
| 4 | 26.0493 | 1.95 | air |  |
| 5 | 21.036 | 3.3 | 1.648311 / 33.75 | element 3 |
| 6 | 36.8972 | d6 | air |  |
| 7 | 23.2886 | 3.5 | 1.5168 / 64.1 | element 4 |
| 8 | -53.7555 | 1 | air |  |
| 9 | infinity | 0.5 | air | stop |
| 10 | 25.4683 | 5.05 | 1.5168 / 64.1 | element 5 |
| 11 | -319.8102 | 0.8 | air |  |
| 12 | -28.11 | 3.55 | 1.7552 / 27.61 | element 6 |
| 13 | 23.8767 | 1.4 | air |  |
| 14 | -90.0174 | 2.7 | 1.74 / 28.19 | element 7 |
| 15 | -21.2045 | 3 | air |  |
| 16 | infinity | d16 | air | second, fixed stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 3, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 45.08073 | mm | 0.216 | printed | Example 3, in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 3, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 55.44507 | mm | 0.3 | printed | Example 3, in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | Example 3, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 75.8776 | mm | 0.4656 | printed | Example 3, in text.md |
| bf_4 | paraxial image from the last surface | position 4 | 45.08008 | mm | 0.006 | printed | Example 3, in text.md |
| m_4 | magnification | position 4 | -0.03333 |  | 0.00016665 | printed | Example 3, in text.md |
| bf_5 | paraxial image from the last surface | position 5 | 48.33359 | mm | 0.006 | printed | Example 3, in text.md |
| m_5 | magnification | position 5 | -0.03333 |  | 0.00016665 | printed | Example 3, in text.md |
| bf_6 | paraxial image from the last surface | position 6 | 74.19407 | mm | 0.006 | printed | Example 3, in text.md |
| m_6 | magnification | position 6 | -0.03333 |  | 0.00016665 | printed | Example 3, in text.md |
| bf_7 | paraxial image from the last surface | position 7 | 45.07138 | mm | 0.006 | printed | Example 3, in text.md |
| m_7 | magnification | position 7 | -0.12656 |  | 0.0006328 | printed | Example 3, in text.md |
| bf_8 | paraxial image from the last surface | position 8 | 55.42704 | mm | 0.006 | printed | Example 3, in text.md |
| m_8 | magnification | position 8 | -0.17578 |  | 0.0008789 | printed | Example 3, in text.md |
| bf_9 | paraxial image from the last surface | position 9 | 75.83419 | mm | 0.006 | printed | Example 3, in text.md |
| m_9 | magnification | position 9 | -0.27281 |  | 0.00136405 | printed | Example 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
