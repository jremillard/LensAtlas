# Zoom lens, 7 elements, 45.34 to 46.57 mm, f/4

- lens: US4974948A/table-4
- source: US4974948A
- example: Table 4 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 45.34 to 46.57
- f_number: 4
- magnification: -0.112 to -0.224
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Asahi Kogaku-Kogyo Kabushiki Kaisha from the patent "Optical device for varying
magification". It has 7 elements with spherical surfaces only. The focal length is 45.34 to 46.57 mm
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
| 1 | 45.34 | 427.45 | 4 | 1.74 | -0.003719051 |
| 2 | 45.95 | 295.97 | 4 | 4.95 | -0.002009957 |
| 3 | 46.57 | 230.22 | 4 | 8.16 | 0.0001505142 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.789 | 4 | 1.80922 / 39.6 | element 1 |
| 2 | 57.2 | 0.1 | air |  |
| 3 | 14.193 | 4.5 | 1.80401 / 42.2 | element 2 |
| 4 | 29.36 | 1.1 | 1.81265 / 25.4 | element 3 |
| 5 | 9.367 | 13.01 | air |  |
| 6 | -10.468 | 1.7 | 1.81265 / 25.4 | element 4 |
| 7 | -15.141 | 0.2 | air |  |
| 8 | -24.217 | 2.73 | 1.69979 / 55.5 | element 5 |
| 9 | -13.382 | 0.1 | air |  |
| 10 | 163.439 | 1.91 | 1.69979 / 55.5 | element 6 |
| 11 | -163.439 | d11 | air |  |
| 12 | -92.147 | 2.5 | 1.71615 / 53.8 | element 7 |
| 13 | -58.79 | 28.94 | air |  |
| 14 | infinity | 0.7 | 1.51825 / 64.1 | cover glass |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.34 | mm | 0.181 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 45.95 | mm | 0.184 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 46.57 | mm | 0.186 | printed | Table 4 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.112 |  | 0.00112 | printed | Table 4 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.168 |  | 0.00168 | printed | Table 4 in text.md |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.224 |  | 0.00224 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 11: the patent prints the radius without a minus sign. The printed focal lengths of the
  front group (f_A) and the rear group (f_B), all three focal lengths and the magnifications need
  the minus sign, so it was lost.
- The indices are those of the e line, as the patent says.
- The object distance is the printed l_A, taken from the first surface. The image then falls on the
  rear face of the cover glass, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
