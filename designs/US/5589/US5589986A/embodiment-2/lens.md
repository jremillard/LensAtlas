# Zoom lens, 9 elements, 6.5 to 65 mm, f/1.8 to 2.9

- lens: US5589986A/embodiment-2
- source: US5589986A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 65
- f_number: 1.8 to 2.9
- half_field_deg: 26 to 2.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 9 elements and 3
aspheric surfaces. The focal length is 6.5 to 65 mm at f/1.8 to 2.9, with a half field of 26 to 2.75
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.5 | 1.8 | 26 | 0.8 | 25.0843 | 5.4351 | 8.3977 | 1.41 |
| 2 | 20.55 | 1.9 | 8.7 | 15.667 | 10.2173 | 4.3349 | 9.4979 | 1.41 |
| 3 | 65 | 2.9 | 2.75 | 24.3843 | 1.5 | 12.3328 | 1.5 | 1.41 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.6441 | 1.1 | 1.80518 / 25.43 | element 1 |
| 2 | 23.3305 | 4.2 | 1.60311 / 60.7 | element 2 |
| 3 | 285.2795 | 0.15 | air |  |
| 4 | 23.0527 | 2.7 | 1.6968 / 55.52 | element 3 |
| 5 | 53.5371 | d5 | air |  |
| 6 | 91.274 | 0.7 | 1.7725 / 49.66 | element 4 |
| 7 | 5.8578 | 3.47 | air |  |
| 8 | -28.3074 | 0.7 | 1.54771 / 62.83 | element 5 |
| 9 | 123.6749 | 2.8 | 1.84666 / 23.78 | element 6 |
| 10 | -26.6866 | d10 | air | asphere |
| 11 | infinity | 1.5 | air | stop |
| 12 | 15.3174 | 3.4 | 1.6779 / 55.33 | element 7, asphere |
| 13 | -21.0759 | 0.8 | air |  |
| 14 | -178.8163 | 0.7 | 1.84666 / 23.78 | element 8 |
| 15 | 16.9823 | d15 | air |  |
| 16 | 23.4535 | 3.5 | 1.58913 / 61.18 | element 9, asphere |
| 17 | -17.9681 | d17 | air |  |
| 18 | infinity | 3.7 | 1.59771 / 62.83 | plate |
| 19 | infinity | 1.6 | 1.5242 / 70.2 | plate |
| 20 | infinity | 1 | air |  |
| 21 | infinity | 0.75 | 1.48749 / 70.2 | plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -2.0964E-04 | 1.2792E-06 | -1.2548E-07 |
| 12 | 0 | -1.2908E-04 | -3.612E-07 | 2.0024E-11 |
| 16 | 0 | -6.4105E-05 | 7.8659E-07 | 1.4537E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.026 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.41 | mm | 0.08 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 20.55 | mm | 0.0822 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.41 | mm | 0.08 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 65 | mm | 0.26 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1.41 | mm | 0.08 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 17 is printed as 17.9681. Used here: -17.9681. Then all three focal lengths
  follow to 0.01 % and the image stays at one place; as printed there is no sharp image near there.
- The image distance is printed as 1.41, but follows as 1.485 at all three positions. So `bf` is
  doubtful; the distance is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
