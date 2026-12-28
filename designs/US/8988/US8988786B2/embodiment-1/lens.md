# Zoom lens, 22 elements, 25 to 65 mm, f/2.6

- lens: US8988786B2/embodiment-1
- source: US8988786B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25 to 65
- f_number: 2.6
- half_field_deg: 31.88 to 13.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 22 elements with spherical surfaces only. The focal length is 25 to 65
mm at f/2.6, with a half field of 31.88 to 13.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 30, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d17 | d24 | d29 | d40 |
|---|---|---|---|---|---|---|---|
| 1 | 25 | 2.6 | 31.88 | 2 | 23.15 | 9 | 49.44 |
| 2 | 40 | 2.6 | 21.24 | 18.21 | 14.96 | 0.97 | 49.44 |
| 3 | 65 | 2.6 | 13.45 | 28.4 | 1.5 | 4.25 | 49.44 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.35495 | 2.1 | 1.772499 / 49.6 | element 1 |
| 2 | 41.22933 | 12.22908 | air |  |
| 3 | -380.22797 | 2 | 1.58913 / 61.14 | element 2 |
| 4 | 98.39664 | 7.84168 | air |  |
| 5 | -92.86928 | 2 | 1.58913 / 61.14 | element 3 |
| 6 | -316.72478 | 2.5 | air |  |
| 7 | 105.42501 | 5.54987 | 1.805181 / 25.42 | element 4 |
| 8 | 825.97252 | 1.71834 | air |  |
| 9 | 160.20088 | 9.37829 | 1.496999 / 81.54 | element 5 |
| 10 | -97.0509 | 10.36281 | air |  |
| 11 | 161.98385 | 2 | 1.805181 / 25.42 | element 6 |
| 12 | 47.48212 | 9.70418 | 1.496999 / 81.54 | element 7 |
| 13 | 969.234 | 0.15372 | air |  |
| 14 | 86.41375 | 9.27635 | 1.48749 / 70.23 | element 8 |
| 15 | -126.27409 | 0.15372 | air |  |
| 16 | 64.28015 | 5.18222 | 1.729157 / 54.68 | element 9 |
| 17 | 214.49049 | d17 | air |  |
| 18 | 154.04994 | 1.15291 | 1.772499 / 49.6 | element 10 |
| 19 | 25.90238 | 4.64707 | air |  |
| 20 | -76.38966 | 1.07605 | 1.58913 / 61.14 | element 11 |
| 21 | 29.22191 | 3.45874 | 1.84666 / 23.78 | element 12 |
| 22 | 233.7032 | 3.39659 | air |  |
| 23 | -27.39565 | 0.99919 | 1.58913 / 61.14 | element 13 |
| 24 | -58.09515 | d24 | air |  |
| 25 | -143.82535 | 3.02257 | 1.58913 / 61.14 | element 14 |
| 26 | -52.50607 | 0.10376 | air |  |
| 27 | 70.73807 | 5.74776 | 1.496999 / 81.54 | element 15 |
| 28 | -35.43497 | 1.07605 | 1.834 / 37.16 | element 16 |
| 29 | -82.65359 | d29 | air |  |
| 30 | infinity | 6.80013 | air | stop |
| 31 | 26.04181 | 4.38025 | 1.651597 / 58.55 | element 17 |
| 32 | 51.97292 | 6.78396 | air |  |
| 33 | 296.75559 | 3.92358 | 1.84666 / 23.78 | element 18 |
| 34 | -39.62446 | 1.03762 | 1.720467 / 34.7 | element 19 |
| 35 | 25.9303 | 10 | air |  |
| 36 | 52.04781 | 10.35747 | 1.496999 / 81.54 | element 20 |
| 37 | -19.85686 | 1.03762 | 1.720467 / 34.7 | element 21 |
| 38 | -47.53798 | 0.2 | air |  |
| 39 | 57.39627 | 4.9822 | 1.43875 / 94.93 | element 22 |
| 40 | -348.94714 | d40 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25 | mm | 0.1 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 49.44 | mm | 0.198 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.44 | mm | 0.198 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 65 | mm | 0.26 | printed | the lens table of Embodiment 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.44 | mm | 0.198 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08988786-1.zmx` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
