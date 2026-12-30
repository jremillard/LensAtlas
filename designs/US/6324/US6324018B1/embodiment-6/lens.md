# Zoom lens, 16 elements, 28.959 to 241.776 mm, f/4.479 to 7.093

- lens: US6324018B1/embodiment-6
- source: US6324018B1
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.959 to 241.776
- f_number: 4.479 to 7.093
- half_field_deg: 37.5 to 5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 16 elements and
3 aspheric surfaces. The focal length is 28.959 to 241.776 mm at f/4.479 to 7.093, with a half field
of 37.5 to 5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 28.959 | 4.479 | 37.5 | 0.901 | 20.207 | 12.238 | 37.779 |
| 2 | 83.659 | 5.71 | 14.05 | 21.012 | 9.471 | 4.11 | 66.629 |
| 3 | 241.776 | 7.093 | 5 | 36.439 | 1.3 | 0.9 | 104.661 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.886 | 2.8 | 1.84666 / 23.78 | element 1 |
| 2 | 57.114 | 8.5 | 1.48749 / 70.23 | element 2 |
| 3 | -282.556 | 0.1 | air |  |
| 4 | 41.197 | 5.15 | 1.48749 / 70.23 | element 3 |
| 5 | 122.275 | d5 | air |  |
| 6 | 76.472 | 1.6 | 1.7725 / 49.6 | element 4 |
| 7 | 15.849 | 5.1 | air | asphere |
| 8 | -97.348 | 1.3 | 1.7725 / 49.6 | element 5 |
| 9 | 45.089 | 0.1 | air |  |
| 10 | 27.73 | 4.2 | 1.80518 / 25.42 | element 6 |
| 11 | -26.009 | 1 | 1.788 / 47.37 | element 7 |
| 12 | 492.13 | 1.964 | air |  |
| 13 | -24.105 | 1.2 | 1.816 / 46.62 | element 8 |
| 14 | -96.507 | d14 | air |  |
| 15 | infinity | 0.65 | air |  |
| 16 | 64.916 | 3.1 | 1.497 / 81.54 | element 9 |
| 17 | -42.644 | 0.12 | air |  |
| 18 | 41.43 | 2.8 | 1.48749 / 70.23 | element 10 |
| 19 | -108.176 | 0.998 | air |  |
| 20 | -36.866 | 1.25 | 1.84666 / 23.78 | element 11 |
| 21 | -108.275 | d21 | air |  |
| 22 | 24.609 | 4 | 1.48749 / 70.23 | element 12, asphere |
| 23 | -311.343 | 4.365 | air |  |
| 24 | 77.869 | 1.65 | 1.7432 / 49.34 | element 13 |
| 25 | 32.885 | 1.142 | air |  |
| 26 | 59.513 | 4.2 | 1.52249 / 59.84 | element 14 |
| 27 | -100.728 | 0.15 | air |  |
| 28 | 41.688 | 4.3 | 1.53172 / 48.84 | element 15 |
| 29 | -69.997 | 1.581 | air |  |
| 30 | -28.86 | 1.5 | 1.816 / 46.62 | element 16, asphere |
| 31 | 203.327 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -1.3922E-06 | 4.1434E-09 | -4.2437E-10 | 5.6556E-12 | -2.9269E-14 |
| 22 | 0 | 5.208E-06 | 9.8832E-09 | 4.5549E-11 | -7.6302E-14 | 0 |
| 30 | 0 | -2.053E-05 | -4.2126E-08 | -1.3722E-11 | -8.1119E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.959 | mm | 0.116 | printed | Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.779 | mm | 0.173754 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 83.659 | mm | 0.335 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 66.629 | mm | 0.501954 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 241.776 | mm | 0.967 | printed | Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 104.661 | mm | 1.450656 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 17 is printed as 42.644 and taken as -42.644. All focal
  lengths and image distances then follow exactly.
- The table was read by an AI from the text of the patent and traced before it was taken.
