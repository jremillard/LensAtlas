# Zoom lens, 7 elements, 39.33 to 111.1 mm, f/4.86 to 11.3

- lens: US6480342B1/embodiment-5
- source: US6480342B1
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 111.1
- f_number: 4.86 to 11.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 39.33 to 111.1 mm at f/4.86 to 11.3. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d13 |
|---|---|---|---|---|
| 1 | 39.33 | 4.86 | 14.51 | 9.602802 |
| 2 | 70.103 | 7.88 | 6.58 | 37.54606 |
| 3 | 111.1 | 11.3 | 2.84 | 74.71841 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.35 | 1.8061 / 40.92 | element 1 |
| 2 | 50 | 0.15 | 1.5254 / 51.81 | element 2 |
| 3 | 75.448 | 5.96 | air | asphere |
| 4 | 77.034 | 1.6 | 1.6727 / 32.1 | element 3 |
| 5 | 25.481 | 4.26 | 1.56384 / 60.7 | element 4 |
| 6 | -14.234 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -81.768 | 2.1 | 1.52542 / 55.78 | element 5, asphere |
| 9 | -219.349 | 0.29 | air |  |
| 10 | -1886.759 | 3.65 | 1.58144 / 40.75 | element 6 |
| 11 | -39.872 | 3.82 | air |  |
| 12 | -10.918 | 1.55 | 1.72916 / 54.68 | element 7 |
| 13 | -48.249 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 22.142 | 1.15887E-04 | 3.41453E-07 | 2.99342E-08 | -7.24684E-10 | 9.31084E-12 |
| 8 | 5.751 | 6.66471E-05 | 1.67567E-07 | 8.31432E-09 | -1.42366E-10 | 1.07706E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 70.103 | mm | 0.28 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 111.1 | mm | 0.444 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The list of terms names surface 10. The table marks surface 8 as aspheric, and only there is the
  image sharp at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
