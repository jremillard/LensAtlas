# Zoom lens, 4 elements, 39.3 to 86.6 mm, f/3.6 to 8.1

- lens: US5327290A/example-20
- source: US5327290A
- example: Example 20 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 86.6
- f_number: 3.6 to 8.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 4 elements and 5 aspheric surfaces. The focal length is 39.3 to 86.6 mm at f/3.6 to 8.1. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent marks the conic by ε = 1 + K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d7 | d9 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | 6.125 | 23.064 | 9.828088 |
| 2 | 58.5 | 5.4 | 6.475 | 18.085 | 25.91295 |
| 3 | 86.6 | 8.1 | 7.125 | 14.5 | 50.76273 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -37.74 | 1.8 | 1.5168 / 64.2 | element 1, asphere |
| 2 | -15.22 | 1 | air |  |
| 3 | -17.076 | 1 | 1.77551 / 37.9 | element 2 |
| 4 | 148.974 | d4 | air | asphere |
| 5 | 29.51 | 4.5 | 1.5168 / 64.2 | element 3 |
| 6 | -13.439 | 2 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | -14.708 | 1.044 | 1.7495 / 50 | element 4, asphere |
| 9 | -210.408 | d9 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.02777 | -8.3452E-05 | -4.7778E-07 | 0 | 0 | 0 |
| 4 | -0.03137 | 3.1118E-05 | 2.5972E-08 | 0 | 0 | 0 |
| 6 | -0.35026 | 2.3514E-05 | 1.7102E-07 | 0 | 0 | 0 |
| 8 | 0.1397 | 2.4642E-05 | -6.95E-08 | -2.4988E-10 | -2.293E-12 | -3.6189E-14 |
| 9 | -0.00915 | 1.9054E-06 | 2.1879E-08 | -7.0301E-10 | 1.4671E-12 | 1.9487E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | Example 20 in text.md |
| f_2 | focal length | position 2 | 58.5 | mm | 0.234 | printed | Example 20 in text.md |
| f_3 | focal length | position 3 | 86.6 | mm | 0.346 | printed | Example 20 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
