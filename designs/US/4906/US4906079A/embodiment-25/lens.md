# Zoom lens, 8 elements, 9 to 50 mm, f/2

- lens: US4906079A/embodiment-25
- source: US4906079A
- example: Embodiment 25 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 50
- f_number: 2
- half_field_deg: 25 to 4.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 9 to 50 mm at f/2, with a half field of 25 to 4.8 degrees.
The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2 | 25 | 0.2 | 1.5 | 44.923 | 11.99989 |
| 2 | 22 | 2 | not given | 25.761 | 12.99 | 7.872 | 11.9999 |
| 3 | 50 | 2 | 4.8 | 40.95 | 1.5 | 4.173 | 11.99985 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.5187 | 1.9286 | 1.76182 / 26.55 | element 1 |
| 2 | 32.2957 | 1.2036 | air |  |
| 3 | 33.9371 | 11 | 1.726 / 53.56 | element 2 |
| 4 | -1560.0207 | d4 | air |  |
| 5 | 61.7642 | 1.5869 | 1.51633 / 64.15 | element 3 |
| 6 | 16.6743 | 6.7 | air |  |
| 7 | -29.0782 | 0.8891 | 1.48749 / 70.2 | element 4 |
| 8 | 32.3847 | d8 | air |  |
| 9 | 53.5427 | 2.5921 | 1.84666 / 23.88 | element 5 |
| 10 | 134.3113 | d10 | air |  |
| 11 | infinity | 1.8313 | air | stop |
| 12 | 18.3673 | 4.8176 | 1.834 / 37.16 | element 6, asphere |
| 13 | -99.426 | 4.0269 | air |  |
| 14 | -14.4882 | 1.3794 | 1.76182 / 26.55 | element 7 |
| 15 | 12.7882 | 0.401 | air |  |
| 16 | 13.0966 | 4.8312 | 1.72916 / 54.68 | element 8 |
| 17 | -11.9825 | 1 | air | asphere |
| 18 | infinity | 5.3 | 1.51633 / 64.15 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0.3854 | -1.415E-05 | -3.1479E-07 | 5.4335E-09 |
| 17 | -1.2792 | 3.7765E-05 | -2.0596E-06 | 6.1381E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | Embodiment 25 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | Embodiment 25 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading gives only a rounded range of focal lengths; the values without a printed counterpart
  are calculated from the table.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.01 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
