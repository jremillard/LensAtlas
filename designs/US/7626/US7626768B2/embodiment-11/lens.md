# Zoom lens, 8 elements, 6.71 to 19.11 mm, f/1.96 to 3.67

- lens: US7626768B2/embodiment-11
- source: US7626768B2
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.71 to 19.11
- f_number: 1.96 to 3.67
- half_field_deg: 35.09 to 13.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 8 elements and 4 aspheric surfaces. The focal length is 6.71 to 19.11 mm at f/1.96 to 3.67, with
a half field of 35.09 to 13.06 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 6.71 | 1.96 | 35.095 | 14 | 7.23 | 0.49167 |
| 2 | 11.33 | 2.58 | 21.73 | 5.92 | 11.54 | 0.494313 |
| 3 | 19.11 | 3.67 | 13.065 | 1.15 | 18.8 | 0.492262 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.622 | 0.72 | 1.80139 / 45.45 | element 1, asphere |
| 2 | 6.259 | 2.66 | air | asphere |
| 3 | 9.86 | 1.5 | 1.92286 / 20.88 | element 2 |
| 4 | 16.423 | 2.52 | air |  |
| 5 | -9.063 | 0.6 | 1.72916 / 54.66 | element 3 |
| 6 | -18.779 | d6 | air |  |
| 7 | 8.982 | 2.15 | 1.497 / 81.61 | element 4 |
| 8 | -100 | 0.1 | air |  |
| 9 | 6.397 | 2.84 | 1.497 / 81.61 | element 5, asphere |
| 10 | 26.611 | 1.07 | air | asphere |
| 11 | 16.986 | 0.46 | 2.1312 / 24.07 | element 6 |
| 12 | 5.793 | 1.78 | air |  |
| 13 | 10.614 | 1.8 | 1.5927 / 35.45 | element 7 |
| 14 | -16.34 | d14 | air |  |
| 15 | -9.688 | 0.6 | 1.7725 / 49.65 | element 8 |
| 16 | -13.28 | 0.5 | air |  |
| 17 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 18 | infinity | 0.64 | air |  |
| 19 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 7.65552E-04 | -3.73883E-05 | 1.05806E-06 | -1.44013E-08 | 8.24195E-11 |
| 2 | 0 | 6.40643E-04 | -4.06795E-05 | 3.142E-07 | 1.86716E-08 | -4.30497E-10 |
| 9 | 0 | -9.82365E-05 | -1.65981E-06 | 1.11062E-07 | -8.98355E-09 | 0 |
| 10 | 0 | 6.50969E-04 | 7.92004E-06 | -6.07931E-07 | 1.03289E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.71 | mm | 0.0268 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 11.33 | mm | 0.0453 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 19.11 | mm | 0.0764 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the fourth lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 7, the front of that element.
