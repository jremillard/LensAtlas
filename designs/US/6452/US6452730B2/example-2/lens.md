# Zoom lens, 6 elements, 32.423 to 77.6 mm, f/4.1 to 5.9

- lens: US6452730B2/example-2
- source: US6452730B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 9
- object: finite
- focal_length_mm: 32.423 to 77.6
- f_number: 4.1 to 5.9
- half_field_deg: 32.8 to 15.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 6 elements with
spherical surfaces only. The focal length is 32.423 to 77.6 mm at f/4.1 to 5.9, with a half field of
32.8 to 15.4 degrees. The table gives 9 positions.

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

| position | focal length | magnification | object distance | F-number | half field (deg) | d4 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | not given | infinity | 4.1 | 32.8 | 30.15666 | 41.43898 |
| 2 | 50 | not given | infinity | not given | not given | 14.92778 | 50.5008 |
| 3 | 77.6 | not given | infinity | 5.9 | 15.4 | 0.99974 | 68.36552 |
| 4 | 34.237 | -0.03333 | 1025.0838 | not given | not given | 32.95758 | 41.43941 |
| 5 | 47.552 | -0.03333 | 1445.0841 | not given | not given | 16.94444 | 50.50122 |
| 6 | 73.8 | -0.03333 | 2273.0828 | not given | not given | 2.29914 | 68.36594 |
| 7 | 32.423 | -0.0714 | 449.2492 | not given | not given | 36.15666 | 41.44092 |
| 8 | 43.357 | -0.09917 | 449.2492 | not given | not given | 20.92778 | 50.50454 |
| 9 | 62.693 | -0.15392 | 449.2492 | not given | not given | 6.99974 | 68.37454 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 309.1941 | 1.6 | 1.620409 / 60.14 | element 1 |
| 2 | 20.5712 | 6.6 | air |  |
| 3 | 23.1461 | 2.5 | 1.68893 / 31.08 | element 2 |
| 4 | 31.9213 | d4 | air |  |
| 5 | 21.0311 | 3.5 | 1.5168 / 64.1 | element 3 |
| 6 | -80.1103 | 0.1 | air |  |
| 7 | 16.678 | 3 | 1.48749 / 70.41 | element 4 |
| 8 | 64.7388 | 1 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | -68.8344 | 3.25 | 1.71736 / 29.46 | element 5 |
| 11 | 14.7456 | 1.5 | air |  |
| 12 | 98.6534 | 2 | 1.74 / 28.19 | element 6 |
| 13 | -44.2911 | 3 | air |  |
| 14 | infinity | d14 | air | second, fixed stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 2, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 41.43898 | mm | 0.216 | printed | Example 2, in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 2, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 50.5008 | mm | 0.3 | printed | Example 2, in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | Example 2, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 68.36552 | mm | 0.4656 | printed | Example 2, in text.md |
| bf_4 | paraxial image from the last surface | position 4 | 41.43941 | mm | 0.006 | printed | Example 2, in text.md |
| m_4 | magnification | position 4 | -0.03333 |  | 0.00016665 | printed | Example 2, in text.md |
| bf_5 | paraxial image from the last surface | position 5 | 50.50122 | mm | 0.006 | printed | Example 2, in text.md |
| m_5 | magnification | position 5 | -0.03333 |  | 0.00016665 | printed | Example 2, in text.md |
| bf_6 | paraxial image from the last surface | position 6 | 68.36594 | mm | 0.006 | printed | Example 2, in text.md |
| m_6 | magnification | position 6 | -0.03333 |  | 0.00016665 | printed | Example 2, in text.md |
| bf_7 | paraxial image from the last surface | position 7 | 41.44092 | mm | 0.006 | printed | Example 2, in text.md |
| m_7 | magnification | position 7 | -0.0714 |  | 0.000357 | printed | Example 2, in text.md |
| bf_8 | paraxial image from the last surface | position 8 | 50.50454 | mm | 0.006 | printed | Example 2, in text.md |
| m_8 | magnification | position 8 | -0.09917 |  | 0.00049585 | printed | Example 2, in text.md |
| bf_9 | paraxial image from the last surface | position 9 | 68.37454 | mm | 0.006 | printed | Example 2, in text.md |
| m_9 | magnification | position 9 | -0.15392 |  | 0.0007696 | printed | Example 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
