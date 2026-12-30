# Wide-angle lens, 17 elements, 13.324 to 13.38 mm, f/2.89

- lens: US6621645B2/example-1
- source: US6621645B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 13.324 to 13.38
- f_number: 2.89
- half_field_deg: 59.15
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Nikon Corporation from the patent "Super wide-angle lens and photographing apparatus
having the same". It has 17 elements and 2 aspheric surfaces. The focal length is 13.324 to 13.38 mm
at f/2.89, with a half field of 59.15 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | magnification | object distance | F-number | half field (deg) | d20 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 13.38 | not given | infinity | 2.89 | 59.15 | 3.77748 | 38.08638 |
| 2 | 13.369 | -0.025 | 509.9354 | not given | not given | 3.44122 | 38.42264 |
| 3 | 13.346 | -0.1 | 108.7109 | not given | not given | 2.4348 | 39.42906 |
| 4 | 13.324 | -0.17292 | 52.3863 | not given | not given | 1.45963 | 40.40423 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.1686 | 3.2 | 1.7725 / 49.61 | element 1 |
| 2 | 29.0414 | 10.45 | air |  |
| 3 | 36.931 | 3.15 | 1.744429 / 49.52 | element 2 |
| 4 | 16.5607 | 8.2 | air | asphere |
| 5 | 49.1426 | 5.45 | 1.5168 / 64.1 | element 3 |
| 6 | 109.6301 | 2.2 | air |  |
| 7 | -1351.7476 | 2.45 | 1.794997 / 45.3 | element 4 |
| 8 | 18 | 0.1 | 1.55223 / 38.7 | element 5 |
| 9 | 18.5889 | 11.55 | air | asphere |
| 10 | 84.9665 | 1.8 | 1.83481 / 42.72 | element 6 |
| 11 | 15.6386 | 15.85 | 1.64769 / 33.8 | element 7 |
| 12 | -36.5124 | 1.2 | air |  |
| 13 | 77.0703 | 6 | 1.53172 / 48.87 | element 8 |
| 14 | -180.4056 | 1.55 | air |  |
| 15 | 59.6966 | 9.3 | 1.53172 / 48.87 | element 9 |
| 16 | -26.7247 | 0.45 | air |  |
| 17 | 126.8401 | 3.85 | 1.51742 / 52.42 | element 10 |
| 18 | -17.4698 | 1.3 | 1.834 / 37.35 | element 11 |
| 19 | 48.0387 | 2 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | -772.3579 | 4 | 1.48749 / 70.24 | element 12 |
| 22 | -13.7605 | 1.3 | 1.7725 / 49.61 | element 13 |
| 23 | -17.5351 | 0.1 | air |  |
| 24 | -341.9896 | 1.3 | 1.794997 / 45.3 | element 14 |
| 25 | 19.3148 | 3.7 | 1.49782 / 82.52 | element 15 |
| 26 | -62.8479 | 0.3 | air |  |
| 27 | 69.1177 | 4 | 1.49782 / 82.52 | element 16 |
| 28 | -17.6971 | 1 | 1.804 / 46.58 | element 17 |
| 29 | -42.0166 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.9388 | -9.7966E-05 | -2.7851E-06 | 2.2262E-08 | -2.63446E-10 | 6.8488E-13 | 6.6684E-17 | -2.8207E-18 | 3.3266E-21 |
| 9 | -0.144 | 7.7972E-05 | 3.2924E-05 | -8.5818E-09 | -1.7984E-11 | -5.7832E-14 | -4.0429E-14 | 1.8565E-16 | -2.4524E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.38 | mm | 0.0535 | printed | Example 1, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.08638 | mm | 0.08028 | printed | Example 1, in text.md |
| bf_2 | paraxial image from the last surface | position 2 | 38.42264 | mm | 0.006 | printed | Example 1, in text.md |
| m_2 | magnification | position 2 | -0.025 |  | 0.000125 | printed | Example 1, in text.md |
| bf_3 | paraxial image from the last surface | position 3 | 39.42906 | mm | 0.006 | printed | Example 1, in text.md |
| m_3 | magnification | position 3 | -0.1 |  | 0.0005 | printed | Example 1, in text.md |
| bf_4 | paraxial image from the last surface | position 4 | 40.40423 | mm | 0.006 | printed | Example 1, in text.md |
| m_4 | magnification | position 4 | -0.17292 |  | 0.0008646 | printed | Example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the largest useful radius of surface 4: 20.79 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
