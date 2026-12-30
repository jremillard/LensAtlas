# Zoom lens, 7 elements, 39.41 to 40.89 mm, f/3.5

- lens: US4974948A/table-3
- source: US4974948A
- example: Table 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 39.41 to 40.89
- f_number: 3.5
- magnification: -0.112 to -0.224
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Asahi Kogaku-Kogyo Kabushiki Kaisha from the patent "Optical device for varying
magification". It has 7 elements with spherical surfaces only. The focal length is 39.41 to 40.89 mm
at f/3.5. The table gives 3 positions.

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
| 1 | 39.41 | 371.25 | 3.5 | 4.13 | 0.0120314 |
| 2 | 40.14 | 258.04 | 3.5 | 6.95 | 0.006686832 |
| 3 | 40.89 | 201.43 | 3.5 | 9.76 | 0.00907951 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.568 | 4.5 | 1.79013 / 44.2 | element 1 |
| 2 | 59.931 | 0.1 | air |  |
| 3 | 13.451 | 5 | 1.80401 / 42.2 | element 2 |
| 4 | 34.906 | 1.1 | 1.81265 / 25.4 | element 3 |
| 5 | 8.758 | 10.48 | air |  |
| 6 | -9.118 | 1.7 | 1.81265 / 25.4 | element 4 |
| 7 | -13.235 | 0.2 | air |  |
| 8 | -41.824 | 3.44 | 1.69979 / 55.5 | element 5 |
| 9 | -14.074 | 0.1 | air |  |
| 10 | 50.021 | 3.5 | 1.69979 / 55.5 | element 6 |
| 11 | 59.315 | d11 | air |  |
| 12 | 652.638 | 2.5 | 1.71615 / 53.8 | element 7 |
| 13 | -118.664 | 17.52 | air |  |
| 14 | infinity | 0.7 | 1.51825 / 64.1 | cover glass |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.41 | mm | 0.158 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 40.14 | mm | 0.161 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 40.89 | mm | 0.164 | printed | Table 3 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.112 |  | 0.00112 | printed | Table 3 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.168 |  | 0.00168 | printed | Table 3 in text.md |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.224 |  | 0.00224 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13: the patent prints the radius without a minus sign. The printed focal lengths of the
  front group (f_A) and the rear group (f_B), all three focal lengths and the magnifications need
  the minus sign, so it was lost.
- The indices are those of the e line, as the patent says.
- The object distance is the printed l_A, taken from the first surface. The image then falls on the
  rear face of the cover glass, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
