# Zoom lens, 8 elements, 28.8 to 72.368 mm, f/4.77 to 10.24

- lens: US6307684B1/embodiment-3
- source: US6307684B1
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 72.368
- f_number: 4.77 to 10.24
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 28.8 to 72.368 mm at f/4.77 to 10.24. The table gives 3
positions.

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
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d11 | d16 |
|---|---|---|---|---|---|
| 1 | 28.8 | 4.77 | 2.58 | 7.67 | 6.75 |
| 2 | 43.063 | 6.68 | 5.97 | 4.22 | 17.2 |
| 3 | 72.368 | 10.24 | 10.6 | 1.1 | 36.98 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.441 | 2.63 | 1.72 / 43.69 | element 1 |
| 2 | 36.685 | 1.13 | air |  |
| 3 | 44.386 | 1 | 1.84666 / 23.78 | element 2 |
| 4 | 16.762 | d4 | air |  |
| 5 | infinity | 0.64 | air | stop |
| 6 | -10.483 | 1.42 | 1.755 / 52.32 | element 3 |
| 7 | -30.452 | 0.17 | air |  |
| 8 | 19.991 | 2.39 | 1.48749 / 70.23 | element 4 |
| 9 | -20.011 | 0.37 | air |  |
| 10 | -79.42 | 2.86 | 1.56384 / 60.67 | element 5, asphere |
| 11 | -11.208 | d11 | air |  |
| 12 | -13.855 | 0.3 | 1.52288 / 52.5 | element 6, asphere |
| 13 | -15.77 | 2.37 | 1.71736 / 29.51 | element 7 |
| 14 | -12.424 | 1.59 | air |  |
| 15 | -9.79 | 1.29 | 1.72916 / 54.68 | element 8 |
| 16 | -142.861 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.309 | -3.06283E-04 | 8.10602E-06 | -1.11498E-06 | 5.4238E-08 |
| 12 | 1.461 | 2.3081E-04 | 2.2547E-06 | -2.6811E-08 | 4.9021E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.75 | mm | 0.1728 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 43.063 | mm | 0.172 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.2 | mm | 0.258378 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 72.368 | mm | 0.289 | printed | Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 36.98 | mm | 0.434208 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A10 of surface 10 is printed with 10^-6 and A8 of surface 12 with 10^-6; both were read with
  10^-8, as in Embodiments 1 and 2: only then do the rays meet at the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
