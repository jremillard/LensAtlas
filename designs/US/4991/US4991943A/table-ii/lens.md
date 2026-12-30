# Zoom lens, 17 elements, 20 to 200 mm, f/3.6 to 5

- lens: US4991943A/table-ii
- source: US4991943A
- example: Table II in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 20 to 200
- f_number: 3.6 to 5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Lenzar Optics Corp. from the patent "Compact zoom lens with high zoom ratio". It has
17 elements with spherical surfaces only. The focal length is 20 to 200 mm at f/3.6 to 5. The table
gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d8 | d15 | d20 | d26 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 20 | 3.6 | 1.9 | 54.2 | 0.82 | 20.2 | 1.27 |
| 2 | 55 | not given | 16.7 | 28.86 | 11.21 | 20.35 | 1.27 |
| 3 | 105 | not given | 24.96 | 15.81 | 17.39 | 18.96 | 1.27 |
| 4 | 200 | 5 | 29.74 | 2.9 | 18.02 | 26.45 | 1.27 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164 | 7 | 1.517 / 64.2 | element 1 |
| 2 | 157 | 31.75 | air |  |
| 3 | 168.42 | 3.65 | 1.699 / 30.1 | element 2 |
| 4 | 60.49 | 0.73 | air |  |
| 5 | 76.5 | 6.5 | 1.487 / 84.5 | element 3 |
| 6 | -112.1 | 0.1 | air |  |
| 7 | 36.6 | 6.55 | 1.487 / 84.5 | element 4 |
| 8 | 843.3 | d8 | air |  |
| 9 | -95.23 | 1.8 | 1.808 / 40.7 | element 5 |
| 10 | 42.06 | 2.1 | air |  |
| 11 | -34.52 | 1.39 | 1.652 / 58.5 | element 6 |
| 12 | 43.14 | 0.1 | air |  |
| 13 | 27.44 | 5.81 | 1.728 / 28.4 | element 7 |
| 14 | -17.97 | 1.25 | 1.772 / 49.6 | element 8 |
| 15 | 40.9 | d15 | air |  |
| 16 | 134.38 | 3.2 | 1.694 / 53.3 | element 9 |
| 17 | -33.35 | 0.11 | air |  |
| 18 | 41.24 | 5 | 1.694 / 53.3 | element 10 |
| 19 | -19.48 | 1.35 | 1.762 / 26.5 | element 11 |
| 20 | 113.67 | d20 | air |  |
| 21 | infinity | 1 | 1.517 / 64.2 | element 12 |
| 22 | infinity | 0.5 | air |  |
| 23 | 11.14 | 2.3 | 1.501 / 37.1 | element 13 |
| 24 | 24.65 | 4.92 | air |  |
| 25 | 976.6 | 5.44 | 1.788 / 30.9 | element 14 |
| 26 | 9.57 | d26 | air |  |
| 27 | infinity | 3 | 1.517 / 64.2 | element 15 |
| 28 | infinity | 0 | air |  |
| 29 | 9.88 | 4 | 1.487 / 70.4 | element 16 |
| 30 | 25.53 | 3.9 | air |  |
| 31 | infinity | 0.76 | 1.517 / 64.2 | element 17 |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20 | mm | 0.08 | printed | Table II in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Table II in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | Table II in text.md |
| f_4 | focal length | position 4 | 200 | mm | 0.8 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 105.43), `f_4`
  (calculated 202.31). The indices are printed with three decimals only.
- The text prints 1.761 / 86.3 for element L8. It is 1.772 / 49.6, the glass of the same element in
  Table I: with it the image stays in place within 0.6 mm and three focal lengths follow within 0.4
  %, as printed the image moves by 7 mm.
- The text prints the F-numbers as "1:36- 1:50"; they have lost the decimal point (3.6 and 5.0).
- Element L17 is a band pass filter. The table puts the picture 1.27 mm behind it. With this space
  the printed length from the first surface to the picture (182.6 mm) follows at all four positions;
  the paraxial focus lies 0.64 to 1.16 mm behind the filter.
- The table was read by an AI from the text of the patent and traced before it was taken.
