# Zoom lens, 8 elements, 39.262 to 110.687 mm, f/4.76 to 10.9

- lens: US6480342B1/embodiment-3
- source: US6480342B1
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.262 to 110.687
- f_number: 4.76 to 10.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 39.262 to 110.687 mm at f/4.76 to 10.9. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d8 | d15 |
|---|---|---|---|---|
| 1 | 39.262 | 4.76 | 12.77 | 8.859076 |
| 2 | 66.685 | 7.6 | 5.63 | 32.74788 |
| 3 | 110.687 | 10.9 | 1.56 | 71.14175 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 743.179 | 1.34 | 1.7432 / 49.34 | element 1 |
| 2 | 55.009 | 0.5 | air |  |
| 3 | 31.611 | 2 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 30.922 | 3.23 | air |  |
| 5 | 55.619 | 2.12 | 1.62004 / 36.26 | element 3 |
| 6 | 14.705 | 7.43 | 1.56384 / 60.7 | element 4 |
| 7 | -14.705 | 1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -163.4 | 1.3 | 1.58313 / 59.38 | element 5 |
| 10 | 77.784 | 0.3 | 1.5254 / 51.81 | element 6 |
| 11 | 59.936 | 1.33 | air | asphere |
| 12 | 49.749 | 4 | 1.58144 / 40.75 | element 7 |
| 13 | -64.921 | 4.45 | air |  |
| 14 | -10.794 | 1.55 | 1.713 / 53.87 | element 8 |
| 15 | -45.518 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 2.016 | -1.02484E-04 | -6.9414E-07 | 1.98592E-09 | -1.51044E-10 | 1.75963E-12 |
| 11 | -12.626 | -5.24756E-05 | -5.68158E-07 | 5.9637E-09 | -1.37564E-10 | 6.36714E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.262 | mm | 0.157 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 66.685 | mm | 0.267 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 110.687 | mm | 0.443 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The list of terms names surface 9. The table marks surface 11 as aspheric, and only there is the
  image sharp.
- The text prints A6 of the second aspheric surface as -5.68158 x -7. It is read as -5.68158 x
  10^-7.
- The table was read by an AI from the text of the patent and traced before it was taken.
