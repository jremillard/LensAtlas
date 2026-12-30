# Zoom lens, 6 elements, 39.5 to 40.55 mm, f/4

- lens: US4974948A/table-9
- source: US4974948A
- example: Table 9 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 39.5 to 40.55
- f_number: 4
- magnification: -0.112 to -0.224
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Asahi Kogaku-Kogyo Kabushiki Kaisha from the patent "Optical device for varying
magification". It has 6 elements with spherical surfaces only. The focal length is 39.5 to 40.55 mm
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

| position | focal length | object distance | F-number | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 39.5 | 376.85 | 4 | 0.83 | -0.008472956 |
| 2 | 40.02 | 262.27 | 4 | 3.6 | -0.001317525 |
| 3 | 40.55 | 204.98 | 4 | 6.38 | -0.001907326 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.12 | 3.3 | 1.80401 / 42.2 | element 1 |
| 2 | 47.768 | 0.1 | air |  |
| 3 | 12.298 | 4 | 1.79013 / 44.2 | element 2 |
| 4 | 27.536 | 1.1 | 1.79192 / 25.7 | element 3 |
| 5 | 8.301 | 10.35 | air |  |
| 6 | -9.781 | 1.7 | 1.81265 / 25.4 | element 4 |
| 7 | -14.596 | 0.2 | air |  |
| 8 | -51.466 | 3.16 | 1.7762 / 49.6 | element 5 |
| 9 | -15.429 | d9 | air |  |
| 10 | -104.497 | 2.5 | 1.60548 / 60.7 | element 6 |
| 11 | -55.749 | 24.38 | air |  |
| 12 | infinity | 0.7 | 1.51825 / 64.1 | cover glass |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.5 | mm | 0.158 | printed | Table 9 in text.md |
| f_2 | focal length | position 2 | 40.02 | mm | 0.16 | printed | Table 9 in text.md |
| f_3 | focal length | position 3 | 40.55 | mm | 0.162 | printed | Table 9 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.112 |  | 0.00112 | printed | Table 9 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.168 |  | 0.00168 | printed | Table 9 in text.md |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.224 |  | 0.00224 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 10: the patent prints the radius without a minus sign. The printed focal lengths of the
  front group (f_A) and the rear group (f_B), all three focal lengths and the magnifications need
  the minus sign, so it was lost.
- The indices are those of the e line, as the patent says.
- The object distance is the printed l_A, taken from the first surface. The image then falls on the
  rear face of the cover glass, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
