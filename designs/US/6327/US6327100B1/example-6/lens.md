# Zoom lens, 10 elements, 39 to 150.3 mm, f/4.63 to 13.19

- lens: US6327100B1/example-6
- source: US6327100B1
- example: Example 6 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 150.3
- f_number: 4.63 to 13.19
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 10 elements and 6
aspheric surfaces. The focal length is 39 to 150.3 mm at f/4.63 to 13.19. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d3 | d12 | d17 |
|---|---|---|---|---|---|
| 1 | 39 | 4.63 | 2 | 7.34685 | 7.11 |
| 2 | 76.1 | 7.53 | 7.33738 | 3.78482 | 24.54 |
| 3 | 150.3 | 13.19 | 10.05958 | 1.61331 | 59.51 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.8696 | 2.95 | 1.48749 / 70.23 | element 1, asphere |
| 2 | -35.3238 | 0.8 | 1.79389 / 43.54 | element 2 |
| 3 | 92.8471 | d3 | air |  |
| 4 | -22.4158 | 0.9 | 1.72916 / 54.68 | element 3, asphere |
| 5 | 700.0836 | 1.0115 | air |  |
| 6 | infinity | 0.8001 | air | stop |
| 7 | 36.3333 | 2.45 | 1.67284 / 32.25 | element 4, asphere |
| 8 | -9.1201 | 0.7 | 1.80752 / 35.64 | element 5 |
| 9 | -22.0252 | 1.7445 | air |  |
| 10 | 25.8006 | 1.05 | 1.80518 / 25.42 | element 6 |
| 11 | 10.8494 | 4.6898 | 1.48749 / 70.23 | element 7 |
| 12 | -16.4473 | d12 | air | asphere |
| 13 | -8.968 | 1.1 | 1.78648 / 40.8 | element 8, asphere |
| 14 | -58.1567 | 5 | 1.80518 / 25.42 | element 9 |
| 15 | -14.7728 | 0.9315 | air | asphere |
| 16 | -12.8419 | 1.35 | 1.78648 / 49.8 | element 10 |
| 17 | -100.1776 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.0073E-05 | 6.8256E-08 | 1.9309E-09 | 4.88E-12 |
| 4 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 7 | 0 | 2.1236E-06 | -1.4352E-06 | 1.1201E-07 | -2.8256E-09 |
| 12 | 0 | 6.8933E-05 | -1.4455E-06 | 2.3666E-08 | -1.3155E-10 |
| 13 | 0 | 2.7859E-04 | -5.0975E-07 | -5.1045E-09 | 5.8428E-10 |
| 15 | 0 | 3.3215E-05 | -5.7698E-07 | 4.285E-11 | 1.2363E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Example 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.11 | mm | 0.234 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 76.1 | mm | 0.304 | printed | Example 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 24.54 | mm | 0.4566 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 150.3 | mm | 0.601 | printed | Example 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 59.51 | mm | 0.9018 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the distance after surface 9 as "d9 ==1.7445". Taken as 1.7445; the printed focal
  lengths and back focus follow from it.
- The index 1.78648 is printed with the Abbe number 40.80 at surface 13 and 49.80 at surface 16. One
  of the two is probably a misprint; both are left as printed.
- The patent labels the two changing spaces d4 and d10 in its table of the zoom positions, but the
  lens table shows that they are d3 and d12.
- The table was read by an AI from the text of the patent and traced before it was taken.
