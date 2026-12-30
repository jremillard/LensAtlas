# Zoom lens, 5 elements, 39 to 68 mm, f/5 to 8.7

- lens: US5663838A/embodiment-6
- source: US5663838A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 68
- f_number: 5 to 8.7
- half_field_deg: 28.4 to 17.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 5
elements and 3 aspheric surfaces. The focal length is 39 to 68 mm at f/5 to 8.7, with a half field
of 28.4 to 17.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.9 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39 | 5 | 28.4 | 13.31 | 13.74 |
| 2 | 50 | 6.4 | 23.2 | 9.2 | 25.1 |
| 3 | 68 | 8.7 | 17.6 | 5.35 | 43.68 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.65 | 1.4 | 1.75084 / 27.7 | element 1 |
| 2 | -45.704 | 0.5 | air |  |
| 3 | 59.493 | 1.6 | 1.58547 / 29.9 | element 2, asphere |
| 4 | 34.428 | 3.04 | air | asphere |
| 5 | 38.376 | 6 | 1.48749 / 70.2 | element 3 |
| 6 | -12.468 | d6 | air |  |
| 7 | -115.816 | 3.23 | 1.58547 / 29.9 | element 4, asphere |
| 8 | -22.549 | 3.55 | air |  |
| 9 | -11.05 | 1.4 | 1.72342 / 38 | element 5 |
| 10 | -196.344 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -7.4507E-05 | -2.7887E-07 | 0 |
| 4 | 0 | 5.9537E-05 | 6.1616E-07 | 0 |
| 7 | 0 | 4.7415E-05 | 1.2268E-07 | 2.4582E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 13.74 | mm | 0.234 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.1 | mm | 0.3 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 43.68 | mm | 0.408 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 10 is -196.344, the patent text has -166.344. Only with
  it do the focal lengths, the back focus and the magnifications of the rear group follow, which the
  patent prints.
- The table was read by an AI from the text of the patent and traced before it was taken.
