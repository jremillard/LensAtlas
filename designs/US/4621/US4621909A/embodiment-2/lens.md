# Camera lens, 7 elements, 51.6 mm, f/1.4

- lens: US4621909A/embodiment-2
- source: US4621909A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 51.6
- f_number: 1.4
- half_field_deg: 22.9
- magnification: -0.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Photographic lens of a great aperture ratio".
It has 7 elements with spherical surfaces only. The focal length is 51.6 mm at f/1.4, with a half
field of 22.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: behind surface 6, at the distance s6 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | s6 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 51.6 | 1.4 | 22.9 | infinity | not given | 13.4 | 6.7 | 0.8 | 38.354569 |
| 2 | not given | not given | not given | 365.642 | -0.15 | 15.416 | 8.716 | 2.413 | 45.208332 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54 | 4.5 | 1.77279 / 49.4 | element 1 |
| 2 | 3692.059 | 0.1 | air |  |
| 3 | 26.393 | 5 | 1.87739 / 38.1 | element 2 |
| 4 | 41.356 | 1.8 | air |  |
| 5 | 85.078 | 1.5 | 1.69895 / 30.1 | element 3 |
| 6 | 18.695 | d6 | air |  |
| 7 | -17.947 | 1.5 | 1.7552 / 27.6 | element 4 |
| 8 | -200 | 6.2 | 1.78797 / 47.5 | element 5 |
| 9 | -27.271 | 0.1 | air |  |
| 10 | -142.734 | 4.6 | 1.77279 / 49.4 | element 6 |
| 11 | -33.578 | d11 | air |  |
| 12 | 143 | 2.2 | 1.80411 / 46.4 | element 7 |
| 13 | -519.733 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.6 | mm | 0.206 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.356 | mm | 0.153 | printed | lens table of Embodiment 2 in text.md |
| image_2 | paraxial image behind the last surface of the table | position 2 | 45.21 | mm | 0.181 | printed | lens table of Embodiment 2 in text.md |
| m_2 | magnification | position 2 | -0.15 |  | 0.005 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.15, like the distance of the image.
