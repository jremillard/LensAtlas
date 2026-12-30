# Zoom lens, 5 elements, 2.9 to 6.5 mm, f/2.9 to 6.5

- lens: US6088169A/embodiment-2
- source: US6088169A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.9 to 6.5
- f_number: 2.9 to 6.5
- half_field_deg: 34.6 to 15.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle zoom lens". It has 5
elements and 3 aspheric surfaces. The focal length is 2.9 to 6.5 mm at f/2.9 to 6.5, with a half
field of 34.6 to 15.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 4.0712 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 2.9 | 2.9 | 34.6 | 10.272 | 1.05 | 1.275 | 0.463 |
| 2 | 5.054 | 5.05 | 21.6 | 6.1915 | 4.2464 | 2.1591 | 0.463 |
| 3 | 6.5 | 6.5 | 15.7 | 4.5862 | 4.1207 | 3.8901 | 0.463 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.5862 | 1.1 | 1.58364 / 30.3 | element 1 |
| 2 | 2.2049 | d2 | air | asphere |
| 3 | 5.4069 | 2.25 | 1.49023 / 57.6 | element 2 |
| 4 | -10.3207 | d4 | air | asphere |
| 5 | 5.1943 | 1.65 | 1.49023 / 57.6 | element 3 |
| 6 | 10.3105 | d6 | air | asphere |
| 7 | -24.6432 | 1 | 1.84667 / 23.8 | element 4 |
| 8 | 2.9933 | 3 | 1.713 / 53.9 | element 5 |
| 9 | -5.601 | 2 | air |  |
| 10 | infinity | 0.55 | 1.51633 / 64.1 | filter or cover plate |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.713296 | 8.3804E-03 | -2.9339E-03 | 1.0524E-03 | -1.1307E-04 |
| 4 | -12.74406 | 1.6003E-04 | 3.4612E-05 | 7.8185E-07 | -4.247E-08 |
| 6 | -19.18479 | 5.276E-03 | -7.1586E-05 | 2.4015E-05 | -9.754E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.9 | mm | 0.0116 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.463 | mm | 0.0174 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 5.054 | mm | 0.0202 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.463 | mm | 0.030324 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 6.5 | mm | 0.026 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.463 | mm | 0.039 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant K of the patent is 1 more than the K of the table here. The last terms are
  printed together with the next surface number ("-1.1307E-44"); taken as -1.1307E-4 and -4.2470E-8.
- The table was read by an AI from the text of the patent and traced before it was taken.
