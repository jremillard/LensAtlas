# Zoom lens for film cameras with 30 times range, 20 elements, 10 to 300 mm

- lens: US4269484A/fig-6
- source: US4269484A
- example: the second lens table, for FIG. 6, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 10 to 300
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Bolex International SA from the patent "Varifocal optical system". It has 21 elements
with spherical surfaces only. The focal length is 10 to 300 mm. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 30. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d5 | d12 | d16 | d19 | d24 | d37 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 1.75 | 38.08 | 27 | 3.64 | 38.23 | 32.1 |
| 2 | 31 | 12.49 | 35.49 | 4.46 | 28.76 | 27.49 | 32.1 |
| 3 | 55 | 19.68 | 32.53 | 2.2 | 33.97 | 20.3 | 32.1 |
| 4 | 97 | 26.88 | 27.35 | 4.46 | 36.92 | 13.1 | 32.1 |
| 5 | 198 | 34.38 | 14.85 | 15 | 38.87 | 5.6 | 32.1 |
| 6 | 300 | 37.62 | 2.22 | 27 | 39.57 | 2.36 | 32.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.83 | 5 | 1.788 / 47.39 | element 1 |
| 2 | infinity | 0.05 | air |  |
| 3 | 49 | 12.5 | 1.719 / 50.41 | element 2 |
| 4 | -73.1 | 2 | 1.721 / 29.25 | element 3 |
| 5 | 65.84 | d5 | air |  |
| 6 | 150 | 1.85 | 1.62 / 60.33 | element 4 |
| 7 | 31.05 | 2.85 | air |  |
| 8 | 114 | 1.5 | 1.62 / 60.33 | element 5 |
| 9 | 26.1 | 5.5 | air |  |
| 10 | -53 | 6.5 | 1.784 / 26.08 | element 6 |
| 11 | -18.5 | 1 | 1.788 / 47.39 | element 7 |
| 12 | -3076.27 | d12 | air |  |
| 13 | -155 | 1.5 | 1.625 / 35.7 | element 8 |
| 14 | 52 | 1.25 | air |  |
| 15 | 91 | 9 | 1.696 / 56.18 | element 9 |
| 16 | -37.39 | d16 | air |  |
| 17 | 28.9 | 7.5 | 1.589 / 61.27 | element 10 |
| 18 | -62.5 | 2 | 1.62 / 36.37 | element 11 |
| 19 | 75 | d19 | air |  |
| 20 | infinity | 1.35 | 1.691 / 54.71 | element 12 |
| 21 | 28.75 | 2.5 | air |  |
| 22 | -142 | 0.85 | 1.62 / 60.33 | element 13 |
| 23 | 9.4 | 3.5 | 1.62 / 36.37 | element 14 |
| 24 | 28.63 | d24 | air |  |
| 25 | 935 | 2 | 1.647 / 33.85 | element 15 |
| 26 | 28.75 | 6 | 1.623 / 58.06 | element 16 |
| 27 | -44.6 | 1 | air |  |
| 28 | infinity | 5 | 1.568 / 56.13 | element 17 |
| 29 | infinity | 3.3 | air |  |
| 30 | 39.15 | 7 | 1.744 / 44.77 | element 18 |
| 31 | 248.55 | 12.35 | air | plane plate, the beam splitter of the viewfinder |
| 32 | -50 | 13.75 | 1.805 / 25.43 | element 19 |
| 33 | 50 | 1.55 | air |  |
| 34 | 667 | 7.45 | 1.67 / 47.11 | element 20 |
| 35 | -38.7 | 0.25 | air |  |
| 36 | 40 | 7.25 | 1.62 / 60.33 | element 21 |
| 37 | -194.55 | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | the second lens table, for FIG. 6, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 32.1 | mm | 1.7 | printed | the second lens table, for FIG. 6, in text.md |
| f_2 | focal length | position 2 | 31 | mm | 0.124 | printed | the second lens table, for FIG. 6, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 32.1 | mm | 1.7 | printed | the second lens table, for FIG. 6, in text.md |
| f_3 | focal length | position 3 | 55 | mm | 0.22 | printed | the second lens table, for FIG. 6, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 32.1 | mm | 1.7 | printed | the second lens table, for FIG. 6, in text.md |
| f_4 | focal length | position 4 | 97 | mm | 0.388 | printed | the second lens table, for FIG. 6, in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 32.1 | mm | 1.7 | printed | the second lens table, for FIG. 6, in text.md |
| f_5 | focal length | position 5 | 198 | mm | 0.792 | printed | the second lens table, for FIG. 6, in text.md |
| bf_5 | paraxial focus from the last surface | position 5 | 32.1 | mm | 1.7 | printed | the second lens table, for FIG. 6, in text.md |
| f_6 | focal length | position 6 | 300 | mm | 1.2 | printed | the second lens table, for FIG. 6, in text.md |
| bf_6 | paraxial focus from the last surface | position 6 | 32.1 | mm | 1.7 | printed | the second lens table, for FIG. 6, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths are up to 3 % shorter than printed, and the image moves by 1.7 mm
  over the zoom range. The radii are printed with three or four digits, and the patent gives them as
  an example "within a deviation of up to 10 %", so everything is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Doubtful values** `f_1`, `f_2`, `f_3`, `f_4`, `f_5`, `f_6` (calculated 9.93375, 30.6772,
  54.0777, 95.3242, 193.128 and 290.779): the reason is given in the notes above.
