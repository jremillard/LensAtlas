# Zoom lens, 4 elements, 39 to 77.5 mm, f/6.1 to 12.2

- lens: US7046455B2/embodiment-2
- source: US7046455B2
- example: Numerical data 2 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 77.5
- f_number: 6.1 to 12.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Variable magnification lens and imaging
apparatus using the same". It has 4 elements and 2 aspheric surfaces. The focal length is 39 to 77.5
mm at f/6.1 to 12.2. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d7 | d9 |
|---|---|---|---|---|
| 1 | 39 | 6.1 | 18.124 | 12.316 |
| 2 | 55 | not given | 13.109 | 28.492 |
| 3 | 77.5 | 12.2 | 9.555 | 51.259 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.57 | 1.6 | 1.64769 / 33.79 | element 1 |
| 2 | -52.7 | 0.5 | air |  |
| 3 | 19.22 | 2.1 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 23.007 | 2.77 | air | asphere |
| 5 | 26.31 | 5.69 | 1.51633 / 64.14 | element 3 |
| 6 | -15.8 | 0.8 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -12.31 | 1.5 | 1.51633 / 64.14 | element 4 |
| 9 | -146.55 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.4038 | -2.5204E-05 | -4.1381E-06 | 3.7364E-07 | -9.9985E-09 | 2.7255E-11 |
| 4 | 1.5353 | 3.7754E-05 | -4.5236E-06 | 5.0344E-07 | -1.3867E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Numerical data 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 12.316 | mm | 0.3 | printed | Numerical data 2 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Numerical data 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 28.492 | mm | 0.3 | printed | Numerical data 2 in text.md |
| f_3 | focal length | position 3 | 77.5 | mm | 0.31 | printed | Numerical data 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 51.259 | mm | 0.3 | printed | Numerical data 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The first half field is printed as 8.3°, a misprint (28.3 in the other embodiments), and left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
