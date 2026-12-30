# Close-up lens, 15 elements, 92.7002 mm, f/2.11

- lens: US12416794B2/table-1
- source: US12416794B2
- example: Example 1, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 92.7002
- f_number: 2.11
- half_field_deg: 12.5792
- wavelength_um: 0.5876
- reading: AI

## Description

A close-up lens by Tamron from a patent on lenses that focus from infinity to life size and closer.
It has 15 elements. For a far object it has 92.7002 mm at f/2.11 and a half field of 12.5792
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.633.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d7 | d11 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 92.7002 | infinity | 2.11 | 12.5792 | 3.0674 | 29.5683 | 2.2 | 10.6298 |
| 2 | 56.4352 | 200.281 | 3.2 | not given | 18.3151 | 14.3206 | 10.2615 | 2.5682 |
| 3 | 38.4725 | 118.114 | 4.2 | not given | 29.3727 | 3.263 | 21.3192 | 2.5682 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 179.9617 | 4.1633 | 1.7725 / 49.62 | element 1 |
| 2 | -384.0735 | 6.8484 | air |  |
| 3 | 79.7721 | 4.2145 | 1.497 / 81.61 | element 2 |
| 4 | 2266.2517 | 0.2 | air |  |
| 5 | 59.699 | 6.1353 | 1.59282 / 68.62 | element 3 |
| 6 | -126.8915 | 1 | 1.84666 / 23.78 | element 4 |
| 7 | 169.662 | d7 | air |  |
| 8 | -250.8703 | 0.8 | 1.804 / 46.53 | element 5 |
| 9 | 106.3512 | 4.5353 | 1.92286 / 20.88 | element 6 |
| 10 | -86.6084 | 0.8 | 1.83481 / 42.74 | element 7 |
| 11 | 43.7378 | d11 | air |  |
| 12 | infinity | 1 | air |  |
| 13 | 77.9391 | 1 | 1.76174 / 26.71 | element 8 |
| 14 | 30.2075 | 7.615 | 1.51106 / 77.74 | element 9 |
| 15 | -89.5658 | 0.2 | air |  |
| 16 | 38.8444 | 5.7779 | 1.6262 / 59.44 | element 10 |
| 17 | -122.0103 | d17 | air |  |
| 18 | infinity | 0 | air |  |
| 19 | 116.2374 | 4 | 1.69671 / 31.7 | element 11 |
| 20 | -38.1606 | 0.8 | 1.8618 / 38.82 | element 12 |
| 21 | 31.2754 | d21 | air |  |
| 22 | 55.8335 | 5.4512 | 1.90925 / 35.35 | element 13 |
| 23 | -46.7074 | 0.911 | air |  |
| 24 | -69.5328 | 1.3 | 1.51004 / 68.81 | element 14 |
| 25 | 38.2703 | 12.9013 | air |  |
| 26 | -23.633 | 1 | 1.84666 / 23.78 | element 15 |
| 27 | -47.7349 | 15 | air |  |
| 28 | infinity | 2.5 | 1.51633 / 64.14 | cover glass |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 92.7002 | mm | 0.371 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 56.4352 | mm | 0.226 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 38.4725 | mm | 0.154 | printed | lens table of Example 1 in text.md |
| m_2 | magnification | position 2 | -0.5 |  | 0.004 | printed | table 1 in text.md |
| m_3 | magnification | position 3 | -1 |  | 0.004 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is the printed imaging distance (object to image) minus the printed total
  length TL.
- The focal length changes because groups move when the lens is focused.
- The table was read by an AI from the text of the patent and traced before it was taken.
