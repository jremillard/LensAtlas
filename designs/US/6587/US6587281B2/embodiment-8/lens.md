# Zoom lens, 11 elements, 5.921 to 58.019 mm, f/2.82 to 3.54

- lens: US6587281B2/embodiment-8
- source: US6587281B2
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.921 to 58.019
- f_number: 2.82 to 3.54
- half_field_deg: 30.25 to 3.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom image pickup optical system". It has
11 elements and 3 aspheric surfaces. The focal length is 5.921 to 58.019 mm at f/2.82 to 3.54, with
a half field of 30.25 to 3.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.921 | 2.82 | 30.25 | 0.87 | 23.14 | 5.03 | 3.5 | 4.95 | 2 |
| 2 | 17.176 | 3.43 | not given | 12.13 | 11.89 | 1.09 | 5.15 | 7.23 | 2 |
| 3 | 58.019 | 3.54 | 3.25 | 21.81 | 2.21 | 0.75 | 10.31 | 2.42 | 2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.231 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 28.759 | 6.7 | 1.497 / 81.54 | element 2 |
| 3 | -360.75 | 0.1 | air |  |
| 4 | 25.924 | 4.1 | 1.72 / 46.02 | element 3 |
| 5 | 90.885 | d5 | air |  |
| 6 | 97.158 | 1.1 | 1.834 / 37.16 | element 4 |
| 7 | 8.088 | 4.3 | air |  |
| 8 | -29.79 | 0.85 | 1.51823 / 58.9 | element 5 |
| 9 | 9.679 | 3.2 | 1.84666 / 23.78 | element 6 |
| 10 | 35.803 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 13.254 | 2 | 1.8061 / 40.92 | element 7, asphere |
| 13 | -671.816 | 1 | air |  |
| 14 | 5.407 | 2.4 | 1.51633 / 64.14 | element 8 |
| 15 | 42.766 | 0.8 | 1.80518 / 25.42 | element 9 |
| 16 | 4.504 | d16 | air |  |
| 17 | 10.659 | 2.7 | 1.58913 / 61.28 | element 10, asphere |
| 18 | -35.937 | d18 | air | asphere |
| 19 | infinity | 3.03 | 1.51633 / 64.14 | element 11 |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -1.594 | 4.77645E-05 | 1.03633E-06 | -4.33729E-08 |
| 17 | 0 | -1.85332E-04 | 1.6869E-06 | 0 |
| 18 | 43.051 | -2.58445E-05 | 1.24478E-06 | 1.79724E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.921 | mm | 0.0237 | printed | Embodiment 8 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2 | mm | 0.03 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 17.176 | mm | 0.0687 | printed | Embodiment 8 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 2 | mm | 0.03 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 58.019 | mm | 0.232 | printed | Embodiment 8 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 2 | mm | 0.03 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table ends at the image, 2 mm behind the last plate; the calculated image lies there at all
  three positions.
- The table prints r17 = 10.559, but the list below it "R411 = 10.659". With 10.659 all three focal
  lengths, the printed f4 = 14.2603 and the image distance follow.
- The patent prints A6 = 1.24478e-5 for surface 18. This is probably a misprint for e-6: the blur
  over the field then falls from 0.048 to 0.015 at the wide end and from 0.029 to 0.003 at the long
  end, and the best image lies at the printed distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
