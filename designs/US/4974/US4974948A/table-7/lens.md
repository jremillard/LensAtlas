# Zoom lens, 7 elements, 45.93 to 47.49 mm, f/3.5

- lens: US4974948A/table-7
- source: US4974948A
- example: Table 7 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 45.93 to 47.49
- f_number: 3.5
- magnification: -0.112 to -0.224
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Asahi Kogaku-Kogyo Kabushiki Kaisha from the patent "Optical device for varying
magification". It has 7 elements with spherical surfaces only. The focal length is 45.93 to 47.49 mm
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

| position | focal length | object distance | F-number | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 45.93 | 427.67 | 3.5 | 1.58 | -0.003304512 |
| 2 | 46.7 | 295.33 | 3.5 | 4.96 | -0.005500003 |
| 3 | 47.49 | 229.16 | 3.5 | 8.34 | -0.007670528 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.374 | 4 | 1.80811 / 46.6 | element 1 |
| 2 | 73.811 | 0.1 | air |  |
| 3 | 14.752 | 5 | 1.80401 / 42.2 | element 2 |
| 4 | 26.37 | 1.1 | 1.81265 / 25.4 | element 3 |
| 5 | 10.124 | 15.18 | air |  |
| 6 | -11.461 | 1.7 | 1.79192 / 25.7 | element 4 |
| 7 | -21.598 | 2.9 | 1.79013 / 44.2 | element 5 |
| 8 | -13.75 | 0.1 | air |  |
| 9 | 224.867 | 3 | 1.68082 / 55.3 | element 6 |
| 10 | -51.182 | d10 | air |  |
| 11 | -131.944 | 2.5 | 1.69979 / 55.5 | element 7 |
| 12 | -65.309 | 26.69 | air |  |
| 13 | infinity | 0.7 | 1.51825 / 64.1 | cover glass |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.93 | mm | 0.184 | printed | Table 7 in text.md |
| f_2 | focal length | position 2 | 46.7 | mm | 0.187 | printed | Table 7 in text.md |
| f_3 | focal length | position 3 | 47.49 | mm | 0.19 | printed | Table 7 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.112 |  | 0.00112 | printed | Table 7 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.168 |  | 0.00168 | printed | Table 7 in text.md |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.224 |  | 0.00224 | printed | Table 7 in text.md |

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
