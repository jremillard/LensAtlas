# Zoom lens, 5 elements, 9 to 36 mm, f/2.8 to 5.9

- lens: US4999007A/embodiment-2
- source: US4999007A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 36
- f_number: 2.8 to 5.9
- half_field_deg: 25 to 6.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 5 elements
and 2 aspheric surfaces. The focal length is 9 to 36 mm at f/2.8 to 5.9, with a half field of 25 to
6.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d5 | d11 |
|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 25 | 33.728 | 17.547 | 13.326 |
| 2 | 20 | not given | not given | 5.801 | 10.805 | 20.06718 |
| 3 | 36 | 5.9 | 6.5 | 3 | 1 | 29.87158 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.2863 | 1.5 | 1.6968 / 56.49 | element 1, asphere |
| 2 | 8.9305 | 3 | air |  |
| 3 | 10.0907 | 2 | 1.68893 / 31.08 | element 2 |
| 4 | 12.549 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 10.7573 | 3.6381 | 1.7865 / 50 | element 3 |
| 7 | -27.3456 | 1.0551 | air |  |
| 8 | -16.8356 | 4.2941 | 1.7847 / 26.22 | element 4 |
| 9 | 39.1256 | 2.5515 | air |  |
| 10 | 68.3012 | 1.5668 | 1.804 / 46.57 | element 5 |
| 11 | 128.6527 | d11 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.806E-05 | 3.8879E-08 | 1.2775E-09 |
| 11 | 0 | 1.8757E-04 | 1.1268E-05 | -1.8129E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 36 | mm | 0.144 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number and field of the middle position are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
