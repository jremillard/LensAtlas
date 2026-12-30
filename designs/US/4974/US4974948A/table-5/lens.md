# Zoom lens, 7 elements, 45.17 to 46.48 mm, f/4

- lens: US4974948A/table-5
- source: US4974948A
- example: Table 5 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 45.17 to 46.48
- f_number: 4
- magnification: -0.112 to -0.224
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Asahi Kogaku-Kogyo Kabushiki Kaisha from the patent "Optical device for varying
magification". It has 7 elements with spherical surfaces only. The focal length is 45.17 to 46.48 mm
at f/4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The Abbe number is that of the d line.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the rear face of the cover glass (l_B in the patent). The last thickness is the
  paraxial image of the object.

| position | focal length | object distance | F-number | d11 | d15 |
|---|---|---|---|---|---|
| 1 | 45.17 | 426.68 | 4 | 3.26 | -0.001832135 |
| 2 | 45.81 | 295.93 | 4 | 6.49 | -0.002377722 |
| 3 | 46.48 | 230.55 | 4 | 9.72 | -0.002683365 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.666 | 3.5 | 1.80922 / 39.6 | element 1 |
| 2 | 51.957 | 0.1 | air |  |
| 3 | 14.695 | 4 | 1.80401 / 42.2 | element 2 |
| 4 | 30.303 | 1.8 | 1.81265 / 25.4 | element 3 |
| 5 | 9.228 | 11.87 | air |  |
| 6 | -9.817 | 1.7 | 1.81265 / 25.4 | element 4 |
| 7 | -13.976 | 0.2 | air |  |
| 8 | -29.496 | 3 | 1.65425 / 58.5 | element 5 |
| 9 | -13.291 | 0.1 | air |  |
| 10 | 248.113 | 2.59 | 1.69979 / 55.5 | element 6 |
| 11 | -248.113 | d11 | air |  |
| 12 | -109.358 | 2.5 | 1.71615 / 53.8 | element 7 |
| 13 | -63.411 | 27.71 | air |  |
| 14 | infinity | 0.7 | 1.51825 / 64.1 | cover glass |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.17 | mm | 0.181 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 45.81 | mm | 0.183 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 46.48 | mm | 0.186 | printed | Table 5 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.112 |  | 0.00112 | printed | Table 5 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.168 |  | 0.00168 | printed | Table 5 in text.md |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.224 |  | 0.00224 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 11 and 12: the patent prints the radius without a minus sign. The printed focal lengths
  of the front group (f_A) and the rear group (f_B), all three focal lengths and the magnifications
  need the minus sign, so it was lost.
- The indices are those of the e line, as the patent says.
- The object distance is the printed l_A, taken from the first surface. The image then falls on the
  rear face of the cover glass, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
