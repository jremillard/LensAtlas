# Zoom lens, 12 elements, 8.97 to 72 mm, f/2

- lens: US5966245A/embodiment-1
- source: US5966245A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.97 to 72
- f_number: 2
- half_field_deg: 25.3 to 3.1
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements and
2 aspheric surfaces. The focal length is 8.97 to 72 mm at f/2, with a half field of 25.3 to 3.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), by its numbers; the patent does not say so in the
  table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.97 | 2 | 25.3 | 1.5 | 42.566 | 4.703 | 0.306 | 9.396243 |
| 2 | 25.03 | 2 | 8.9 | 24.957 | 19.116 | 2.891 | 2.132 | 9.368722 |
| 3 | 72 | 2 | 3.1 | 42.069 | 2 | 4.795 | 0.229 | 9.37784 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.1073 | 1.8 | 1.85504 / 23.78 | element 1 |
| 2 | 48.6092 | 5.4 | 1.62032 / 63.39 | element 2 |
| 3 | -550.6664 | 0.1 | air |  |
| 4 | 45.257 | 3.8 | 1.4572 / 90.31 | element 3 |
| 5 | 131.6894 | d5 | air |  |
| 6 | 529.1017 | 1 | 1.62032 / 63.39 | element 4 |
| 7 | 14.4314 | 5.3395 | air |  |
| 8 | -22.5219 | 1 | 1.62032 / 63.39 | element 5 |
| 9 | 62.628 | 0.2 | air |  |
| 10 | 33.9831 | 2 | 1.84281 / 21 | element 6 |
| 11 | 233.4402 | d11 | air |  |
| 12 | infinity | 1.1 | air | stop |
| 13 | 23.0027 | 5.4399 | 1.49845 / 81.61 | element 7, asphere |
| 14 | -12.8087 | 1 | 1.65425 / 58.52 | element 8 |
| 15 | -57.397 | d15 | air |  |
| 16 | 85.7734 | 3.5883 | 1.59446 / 68.3 | element 9 |
| 17 | -42.5755 | 0.1 | air |  |
| 18 | 21.1073 | 1.3831 | 1.81264 / 25.43 | element 10 |
| 19 | 10.1527 | 4.0868 | 1.6743 / 47.25 | element 11 |
| 20 | -316.4787 | d20 | air |  |
| 21 | 9.4073 | 1.5087 | 1.57366 / 50.8 | element 12, asphere |
| 22 | 6.5254 | 3.3484 | air |  |
| 23 | infinity | 5 | 1.51825 / 64.15 | filter |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -3.128E-05 | 4.3217E-08 | 2.3724E-10 |
| 21 | 0 | 2.6769E-05 | 3.702E-07 | 1.1006E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.97 | mm | 0.0359 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 25.03 | mm | 0.1 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 0.288 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The line of surface 15 is missing in the text. Its radius, -57.397, is calculated here: with this
  one number all three focal lengths follow within 0.03 % and the image stays in place. The space
  behind it is the printed D_3.
- The table was read by an AI from the text of the patent and traced before it was taken.
